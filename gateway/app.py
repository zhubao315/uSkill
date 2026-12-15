"""ZHUBAO Agent Gateway — protected read-only entry over uSkill.

v1 (Round 2 PROMPT 02) is deliberately read-only: discovery, routing and
readback. It never executes a skill, never writes to Agent directories, and
never holds provider secrets. Write paths (task execution, approvals POST)
arrive only after the security acceptance in docs/gateway/THREAT_MODEL.md.

Usage:

    uvicorn gateway.app:app --port 8931
    # or: USKILL_GATEWAY_MODE=PRIVATE_NETWORK USKILL_GATEWAY_TOKENS=t1:alice python -m gateway.app
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from core.uskills import __version__
from core.uskills.agent_registry import AgentRegistry
from core.uskills.governance.audit import AuditLogger
from core.uskills.registry import SkillRegistryV3
from core.uskills.router import TaskRouter
from core.uskills.runtime.state import RunStore, StepState

from .auth import TOKEN_ENV, VALID_MODES, GatewayAuth, Principal, load_tokens
from .errors import GatewayError, gateway_error_handler
from .tasks import TaskRecord, TaskStore

DEFAULT_MODE = os.environ.get("USKILL_GATEWAY_MODE", "LOCAL")
DEFAULT_SKILLS_ROOT = os.environ.get("USKILL_GATEWAY_SKILLS", "skills")
DEFAULT_STATE_DIR = os.environ.get("USKILL_GATEWAY_STATE", ".uskills/gateway")
DEFAULT_AGENTS_FILE = os.environ.get("USKILL_GATEWAY_AGENTS", "")


class TaskCreateRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    limit: int = Field(default=5, ge=1, le=20)


def create_gateway_app(
    *,
    mode: str = DEFAULT_MODE,
    skills_root: str | Path = DEFAULT_SKILLS_ROOT,
    state_dir: str | Path = DEFAULT_STATE_DIR,
    agents_file: str | Path | None = None,
    tokens: dict[str, Principal] | None = None,
    rate_limit: int = 120,
    rate_window_s: float = 60.0,
) -> FastAPI:
    app = FastAPI(title="ZHUBAO Agent Gateway", version=__version__)
    # Fail fast on invalid mode/token configuration (middleware builds lazily,
    # so validate here rather than at first request).
    if mode not in VALID_MODES:
        raise ValueError(f"invalid gateway mode {mode!r}")
    resolved_tokens = tokens if tokens is not None else load_tokens()
    if mode != "LOCAL" and not resolved_tokens:
        raise ValueError(f"mode {mode} requires at least one token ({TOKEN_ENV})")
    # GatewayError must be handled by ExceptionMiddleware (no re-raise); the
    # generic Exception handler is only a 500 backstop.
    app.add_exception_handler(GatewayError, gateway_error_handler)
    app.add_exception_handler(Exception, gateway_error_handler)
    app.add_middleware(
        GatewayAuth,
        mode=mode,
        tokens=resolved_tokens,
        rate_limit=rate_limit,
        rate_window_s=rate_window_s,
    )

    registry = SkillRegistryV3(skills_root)
    router = TaskRouter(registry.all_records())
    runs = RunStore(Path(state_dir) / "runs")
    tasks = TaskStore(Path(state_dir) / "tasks")
    audit = AuditLogger(Path(state_dir) / "audit.jsonl")
    agents_path = (
        Path(agents_file)
        if agents_file
        else (Path(DEFAULT_AGENTS_FILE) if DEFAULT_AGENTS_FILE else None)
    )
    agent_registry: AgentRegistry | None = None
    if agents_path and Path(agents_path).is_file():
        agent_registry = AgentRegistry.from_file(agents_path)

    def _principal(request: Request) -> str:
        p: Principal | None = getattr(request.state, "principal", None)
        return p.principal_id if p else "local"

    # ---- health (unauthenticated by design: liveness probes) ----
    @app.get("/healthz")
    def healthz() -> dict[str, Any]:
        return {
            "status": "ok",
            "version": __version__,
            "mode": mode,
            "execution": "read-only",  # honesty: v1 never executes
            "skills_indexed": len(registry.all_records()),
            "agents_loaded": agent_registry is not None,
        }

    # ---- agents ----
    @app.get("/v1/agents")
    def list_agents(request: Request) -> dict[str, Any]:
        if agent_registry is None:
            return {
                "agents": [],
                "note": "no agent registry file configured (USKILL_GATEWAY_AGENTS); "
                "the ecosystem registry lives in zhubao315.github.io",
            }
        return {"agents": [a.to_dict() for a in agent_registry.all()]}

    @app.get("/v1/agents/{agent_id}")
    def get_agent(agent_id: str, request: Request) -> JSONResponse:
        if agent_registry is None:
            raise GatewayError(
                404,
                "agent_registry_not_configured",
                "no agent registry file configured",
            )
        record = agent_registry.get(agent_id)
        if record is None:
            raise GatewayError(404, "agent_not_found", f"agent {agent_id!r} not found")
        return JSONResponse(record.to_dict())

    # ---- skills ----
    @app.get("/v1/skills")
    def list_skills(request: Request) -> dict[str, Any]:
        return {"skills": [r.to_dict() for r in registry.all_records()]}

    @app.get("/v1/skills/{skill_id}")
    def get_skill(skill_id: str, request: Request) -> JSONResponse:
        record = registry.record(skill_id)
        if record is None:
            # also accept the bare name (skill_id carries a format prefix,
            # e.g. "agent-skill:code-review")
            record = next((r for r in registry.all_records() if r.name == skill_id), None)
        if record is None:
            raise GatewayError(404, "skill_not_found", f"skill {skill_id!r} not found")
        return JSONResponse(record.to_dict())

    # ---- tasks (routing only in v1) ----
    @app.post("/v1/tasks", status_code=201)
    def create_task(body: TaskCreateRequest, request: Request) -> JSONResponse:
        result = router.route(body.query, limit=body.limit)
        record = TaskRecord(
            task_id=TaskStore.new_task_id(),
            query=body.query,
            principal_id=_principal(request),
            matches=[m.to_dict() for m in result.matches],
            note="v1 gateway routes only; execution arrives with the executor milestone",
        )
        tasks.save(record)
        audit.log(
            "gateway.task_routed",
            skill_id=",".join(m.skill_id for m in result.matches),
            principal=record.principal_id,
            task_id=record.task_id,
        )
        return JSONResponse(record.to_dict(), status_code=201)

    @app.get("/v1/tasks")
    def list_tasks(request: Request, limit: int = 50) -> dict[str, Any]:
        return {"tasks": [t.to_dict() for t in tasks.list_tasks(limit=min(limit, 200))]}

    @app.get("/v1/tasks/{task_id}")
    def get_task(task_id: str, request: Request) -> JSONResponse:
        record = tasks.load(task_id)
        if record is None:
            raise GatewayError(404, "task_not_found", f"task {task_id!r} not found")
        return JSONResponse(record.to_dict())

    # ---- runs (readback) ----
    @app.get("/v1/runs")
    def list_runs(request: Request) -> dict[str, Any]:
        ids = runs.list_runs()
        return {"run_ids": ids[:200], "count": len(ids)}

    @app.get("/v1/runs/{run_id}")
    def get_run(run_id: str, request: Request) -> JSONResponse:
        try:
            record = runs.load(run_id)
        except FileNotFoundError as err:
            raise GatewayError(404, "run_not_found", f"run {run_id!r} not found") from err
        audit.log("gateway.run_read", run_id=run_id, principal=_principal(request))
        return JSONResponse(record.to_dict())

    # ---- approvals (read-only view in v1) ----
    @app.get("/v1/approvals")
    def list_approvals(request: Request) -> dict[str, Any]:
        waiting = []
        for run_id in runs.list_runs():
            try:
                record = runs.load(run_id)
            except FileNotFoundError:
                continue
            if record.status == StepState.WAITING_APPROVAL:
                waiting.append(
                    {
                        "run_id": run_id,
                        "skill_id": record.skill_id,
                        "started_at": record.started_at,
                    }
                )
        return {
            "approvals": waiting,
            "note": "v1 is read-only: approve/deny via the local uSkill CLI "
            "(uskills runtime resume); POST arrives with the executor milestone",
        }

    # ---- events (audit tail) ----
    @app.get("/v1/events")
    def list_events(request: Request, limit: int = 100) -> dict[str, Any]:
        events = audit.read()
        return {"events": events[-min(limit, 500) :], "count": len(events)}

    return app


# uvicorn gateway.app:app
app = create_gateway_app()

if __name__ == "__main__":  # pragma: no cover
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("USKILL_GATEWAY_PORT", "8931")))
