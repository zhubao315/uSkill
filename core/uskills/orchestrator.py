"""Workflow orchestration: multi-skill plans with checkpoints and resume.

Evolution R3 (Agent First). The single-skill runtime (:mod:`core.uskills.
runtime.engine`) already handles DAG sub-skills, retries, cancellation and
approval gates for one skill execution. This module adds the layer above:
a *workflow* is an ordered plan of independent skill steps with input
contracts, optional approval gates, durable checkpoints and resume.

Design rules:

- The step executor is injected (:class:`WorkflowRunner` takes a callable),
  so orchestration is fully testable offline and never fabricates results.
- Approval-gated steps never run without an explicit approval decision;
  a denied step is recorded as ``denied`` (never silently skipped).
- Checkpoints are plain JSON via :class:`WorkflowRun.save`/``load``; a
  resumed run re-executes only steps that did not succeed.
- Failure is honest: a failed step stops the workflow, keeps prior outputs,
  and records the error verbatim.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path
from typing import Any

from .errors import USkillError


class WorkflowStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    BLOCKED = "blocked"  # an approval-gated step was denied
    CANCELLED = "cancelled"


class StepStatus(StrEnum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"
    DENIED = "denied"
    CANCELLED = "cancelled"


class WorkflowError(USkillError):
    """Raised for invalid workflow plans."""


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


@dataclass
class WorkflowStep:
    """One skill invocation inside a workflow."""

    step_id: str
    skill_id: str
    inputs: dict[str, Any] = field(default_factory=dict)
    requires_approval: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "step_id": self.step_id,
            "skill_id": self.skill_id,
            "inputs": dict(self.inputs),
            "requires_approval": self.requires_approval,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkflowStep:
        return cls(
            step_id=str(data["step_id"]),
            skill_id=str(data["skill_id"]),
            inputs=dict(data.get("inputs") or {}),
            requires_approval=bool(data.get("requires_approval", False)),
        )


@dataclass
class WorkflowPlan:
    """An ordered, validated plan of workflow steps."""

    workflow_id: str
    name: str = ""
    steps: list[WorkflowStep] = field(default_factory=list)

    def validate(self) -> None:
        if not self.workflow_id.strip():
            raise WorkflowError("workflow_id must be non-empty")
        if not self.steps:
            raise WorkflowError("workflow plan requires at least one step")
        seen: set[str] = set()
        for step in self.steps:
            if not step.step_id.strip() or not step.skill_id.strip():
                raise WorkflowError("every step needs a non-empty step_id and skill_id")
            if step.step_id in seen:
                raise WorkflowError(f"duplicate step_id: {step.step_id}")
            seen.add(step.step_id)

    def to_dict(self) -> dict[str, Any]:
        return {
            "workflow_id": self.workflow_id,
            "name": self.name,
            "steps": [s.to_dict() for s in self.steps],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkflowPlan:
        return cls(
            workflow_id=str(data["workflow_id"]),
            name=str(data.get("name", "")),
            steps=[WorkflowStep.from_dict(s) for s in data.get("steps") or []],
        )


@dataclass
class StepOutcome:
    step_id: str
    status: StepStatus = StepStatus.PENDING
    output: Any = None
    error: str = ""
    started_at: str = ""
    finished_at: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "step_id": self.step_id,
            "status": self.status.value,
            "output": self.output,
            "error": self.error,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> StepOutcome:
        return cls(
            step_id=str(data["step_id"]),
            status=StepStatus(data.get("status", "pending")),
            output=data.get("output"),
            error=str(data.get("error", "")),
            started_at=str(data.get("started_at", "")),
            finished_at=str(data.get("finished_at", "")),
        )


@dataclass
class WorkflowRun:
    """Durable execution record for one workflow run."""

    run_id: str
    plan: WorkflowPlan
    status: WorkflowStatus = WorkflowStatus.PENDING
    outcomes: dict[str, StepOutcome] = field(default_factory=dict)
    created_at: str = field(default_factory=_now)
    updated_at: str = field(default_factory=_now)

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "status": self.status.value,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "plan": self.plan.to_dict(),
            "outcomes": [o.to_dict() for o in self.outcomes.values()],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> WorkflowRun:
        run = cls(
            run_id=str(data["run_id"]),
            plan=WorkflowPlan.from_dict(data["plan"]),
            status=WorkflowStatus(data.get("status", "pending")),
            created_at=str(data.get("created_at", "")),
            updated_at=str(data.get("updated_at", "")),
        )
        run.outcomes = {
            o.step_id: o for o in (StepOutcome.from_dict(x) for x in data.get("outcomes") or [])
        }
        return run

    def save(self, path: str | Path) -> Path:
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(self.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return target

    @classmethod
    def load(cls, path: str | Path) -> WorkflowRun:
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


StepExecutor = Callable[[WorkflowStep, dict[str, Any]], Any]
ApprovalGate = Callable[[WorkflowStep], bool]
CancelCheck = Callable[[], bool]


class WorkflowRunner:
    """Execute and resume workflow plans with an injected step executor."""

    def __init__(
        self,
        executor: StepExecutor,
        *,
        approval: ApprovalGate | None = None,
        cancelled: CancelCheck | None = None,
    ) -> None:
        self._executor = executor
        self._approval = approval
        self._cancelled = cancelled

    def execute(self, plan: WorkflowPlan) -> WorkflowRun:
        plan.validate()
        run = WorkflowRun(run_id=f"wf-{plan.workflow_id}", plan=plan)
        for step in plan.steps:
            run.outcomes[step.step_id] = StepOutcome(step_id=step.step_id)
        return self._drive(run)

    def resume(self, run: WorkflowRun) -> WorkflowRun:
        """Re-run every step that did not succeed; prior outputs are kept."""
        for step in run.plan.steps:
            outcome = run.outcomes.get(step.step_id)
            if outcome is None or outcome.status is not StepStatus.SUCCESS:
                run.outcomes[step.step_id] = StepOutcome(step_id=step.step_id)
        return self._drive(run)

    def _drive(self, run: WorkflowRun) -> WorkflowRun:
        run.status = WorkflowStatus.RUNNING
        for step in run.plan.steps:
            outcome = run.outcomes[step.step_id]
            if outcome.status is StepStatus.SUCCESS:
                continue  # checkpoint hit
            if self._cancelled and self._cancelled():
                for pending in run.plan.steps:
                    outcome = run.outcomes[pending.step_id]
                    if outcome.status is StepStatus.PENDING:
                        outcome.status = StepStatus.CANCELLED
                        outcome.error = "workflow cancelled before step started"
                        outcome.finished_at = _now()
                run.status = WorkflowStatus.CANCELLED
                run.updated_at = _now()
                return run
            if step.requires_approval:
                approved = bool(self._approval(step)) if self._approval else False
                if not approved:
                    outcome.status = StepStatus.DENIED
                    outcome.error = "approval gate: step requires explicit approval, none granted"
                    outcome.finished_at = _now()
                    run.status = WorkflowStatus.BLOCKED
                    run.updated_at = _now()
                    return run
            outcome.started_at = _now()
            try:
                outcome.output = self._executor(step, dict(step.inputs))
                outcome.status = StepStatus.SUCCESS
            except Exception as exc:  # recorded verbatim; never fabricated
                outcome.status = StepStatus.FAILED
                outcome.error = f"{type(exc).__name__}: {exc}"
                outcome.finished_at = _now()
                run.status = WorkflowStatus.FAILED
                run.updated_at = _now()
                return run
            outcome.finished_at = _now()
        run.status = WorkflowStatus.COMPLETED
        run.updated_at = _now()
        return run


def load_plan(path: str | Path) -> WorkflowPlan:
    """Load a workflow plan JSON file (validates structure)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    plan = WorkflowPlan.from_dict(data)
    plan.validate()
    return plan


__all__ = [
    "WorkflowPlan",
    "WorkflowStep",
    "WorkflowRun",
    "StepOutcome",
    "WorkflowRunner",
    "WorkflowStatus",
    "StepStatus",
    "WorkflowError",
    "load_plan",
]
