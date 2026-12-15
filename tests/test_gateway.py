"""Gateway API + auth + rate-limit tests (Round 2 PROMPT 02).

Real HTTP via httpx ASGITransport against the real FastAPI app; skills come
from a tmp dir with real SKILL.md fixtures — no mocked registry internals.
"""

from __future__ import annotations

import json
from pathlib import Path

import httpx
import pytest

from gateway.app import create_gateway_app
from gateway.auth import Principal


def _skill(root: Path, name: str, description: str) -> None:
    d = root / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {description}\n---\n\n# Body\n",
        encoding="utf-8",
    )


@pytest.fixture()
def env(tmp_path: Path):
    skills = tmp_path / "skills"
    skills.mkdir()
    _skill(skills, "code-review", "Review code for quality and security")
    _skill(skills, "run-report", "Weekly running report from activity data")
    agents_file = tmp_path / "agents.json"
    agents_file.write_text(
        json.dumps(
            {
                "agents": [
                    {
                        "id": "active-life-insight",
                        "name": "Active Life Insight",
                        "description": "sports health",
                        "verification_status": "VERIFIED",
                    }
                ]
            }
        ),
        encoding="utf-8",
    )
    return {"skills": skills, "state": tmp_path / "state", "agents": agents_file}


def _client(env, **kw):
    app = create_gateway_app(
        mode="LOCAL",
        skills_root=env["skills"],
        state_dir=env["state"],
        agents_file=env["agents"],
        tokens={},
        **kw,
    )
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://gw")


@pytest.mark.anyio
async def test_healthz_reports_read_only_and_version(env):
    async with _client(env) as c:
        r = await c.get("/healthz")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["execution"] == "read-only"
    assert body["agents_loaded"] is True


@pytest.mark.anyio
async def test_skills_and_agents_discovery(env):
    async with _client(env) as c:
        skills = (await c.get("/v1/skills")).json()["skills"]
        agents = (await c.get("/v1/agents")).json()["agents"]
        one = await c.get("/v1/skills/code-review")
        missing = await c.get("/v1/skills/nope")
        agent_one = await c.get("/v1/agents/active-life-insight")
    assert {s["name"] for s in skills} >= {"code-review", "run-report"}
    assert agents[0]["id"] == "active-life-insight"
    assert one.status_code == 200
    assert missing.status_code == 404
    assert missing.json()["error"]["code"] == "skill_not_found"
    assert agent_one.status_code == 200


@pytest.mark.anyio
async def test_task_routing_persisted_and_audited(env):
    async with _client(env) as c:
        created = await c.post("/v1/tasks", json={"query": "给我一份跑步周报 run report"})
        assert created.status_code == 201
        body = created.json()
        assert body["execution"] == "NOT_STARTED"  # honesty: routing only
        assert any(m["skill_id"].endswith("run-report") for m in body["matches"])
        got = await c.get(f"/v1/tasks/{body['task_id']}")
        listing = await c.get("/v1/tasks")
        events = await c.get("/v1/events")
    assert got.json()["task_id"] == body["task_id"]
    assert body["task_id"] in [t["task_id"] for t in listing.json()["tasks"]]
    assert any(
        e.get("action", "").endswith("task_routed") or "task_routed" in json.dumps(e)
        for e in events.json()["events"]
    )


@pytest.mark.anyio
async def test_approvals_and_runs_readback(env):
    async with _client(env) as c:
        approvals = await c.get("/v1/approvals")
        runs = await c.get("/v1/runs")
        missing = await c.get("/v1/runs/run-does-not-exist")
    assert approvals.status_code == 200
    assert "read-only" in approvals.json()["note"]
    assert runs.json()["count"] == 0
    assert missing.status_code == 404
    assert missing.json()["error"]["code"] == "run_not_found"


# ---- auth mode ----


def _remote_client(env, tokens, **kw):
    app = create_gateway_app(
        mode="PRIVATE_NETWORK",
        skills_root=env["skills"],
        state_dir=env["state"],
        agents_file=env["agents"],
        tokens=tokens,
        **kw,
    )
    return httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://gw")


@pytest.mark.anyio
async def test_private_network_mode_requires_token(env):
    tokens = {"sekret": Principal(principal_id="alice")}
    async with _remote_client(env, tokens) as c:
        health = await c.get("/healthz")  # public liveness probe by contract
        no_token = await c.get("/v1/skills")
        bad = await c.get("/v1/skills", headers={"Authorization": "Bearer wrong"})
        ok = await c.get("/v1/skills", headers={"Authorization": "Bearer sekret"})
    assert health.status_code == 200  # /healthz needs no token in any mode
    assert health.json()["execution"] == "read-only"
    assert no_token.status_code == 401
    assert no_token.json()["error"]["code"] == "unauthorized"
    assert bad.status_code == 401
    assert ok.status_code == 200
    assert ok.headers.get("X-Request-Id")


def test_private_network_mode_rejects_empty_tokens(env):
    with pytest.raises(ValueError):
        create_gateway_app(
            mode="PRIVATE_NETWORK",
            skills_root=env["skills"],
            state_dir=env["state"],
            tokens={},
        )


@pytest.mark.anyio
async def test_rate_limit_returns_429(env):
    tokens = {"t": Principal(principal_id="bob")}
    async with _remote_client(env, tokens, rate_limit=3, rate_window_s=60) as c:
        codes = [
            (await c.get("/v1/skills", headers={"Authorization": "Bearer t"})).status_code
            for _ in range(5)
        ]
    assert codes[:3] == [200, 200, 200]
    assert 429 in codes


@pytest.mark.anyio
async def test_unauthorized_never_leaks_data(env):
    tokens = {"t": Principal(principal_id="bob")}
    async with _remote_client(env, tokens) as c:
        r = await c.get("/v1/skills")
    assert "skills" not in r.text
    assert r.json()["error"]["request_id"]  # traceable
