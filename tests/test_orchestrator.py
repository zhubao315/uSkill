"""Tests for workflow orchestration: checkpoints, resume, approval, cancel."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from core.uskills.orchestrator import (
    StepStatus,
    WorkflowError,
    WorkflowPlan,
    WorkflowRun,
    WorkflowRunner,
    WorkflowStatus,
    WorkflowStep,
    load_plan,
)


def _plan() -> WorkflowPlan:
    return WorkflowPlan(
        workflow_id="weekly-review",
        name="ACTIVE Weekly Intelligence",
        steps=[
            WorkflowStep("collect", "health-summary", {"days": 7}),
            WorkflowStep("analyze", "training-analysis", {"metric": "pace"}),
            WorkflowStep("report", "report-writer", requires_approval=True),
        ],
    )


def test_happy_path_runs_all_steps_in_order() -> None:
    calls: list[str] = []

    def executor(step: WorkflowStep, inputs: dict) -> dict:
        calls.append(step.step_id)
        return {"ok": True, "inputs": inputs}

    run = WorkflowRunner(executor, approval=lambda step: True).execute(_plan())
    assert run.status is WorkflowStatus.COMPLETED
    assert calls == ["collect", "analyze", "report"]
    assert all(o.status is StepStatus.SUCCESS for o in run.outcomes.values())


def test_approval_gate_denies_without_grant() -> None:
    calls: list[str] = []

    def executor(step: WorkflowStep, inputs: dict) -> dict:
        calls.append(step.step_id)
        return {}

    run = WorkflowRunner(executor, approval=lambda step: False).execute(_plan())
    assert run.status is WorkflowStatus.BLOCKED
    assert calls == ["collect", "analyze"]  # gated step never executed
    assert run.outcomes["report"].status is StepStatus.DENIED
    assert "approval" in run.outcomes["report"].error


def test_missing_approval_callable_denies_by_default() -> None:
    run = WorkflowRunner(lambda s, i: {}).execute(_plan())
    assert run.status is WorkflowStatus.BLOCKED
    assert run.outcomes["report"].status is StepStatus.DENIED


def test_failure_stops_workflow_and_records_error_verbatim() -> None:
    def executor(step: WorkflowStep, inputs: dict) -> dict:
        if step.step_id == "analyze":
            raise ValueError("sample size too small")
        return {}

    run = WorkflowRunner(executor, approval=lambda s: True).execute(_plan())
    assert run.status is WorkflowStatus.FAILED
    assert run.outcomes["collect"].status is StepStatus.SUCCESS
    assert run.outcomes["analyze"].error == "ValueError: sample size too small"
    assert run.outcomes["report"].status is StepStatus.PENDING


def test_resume_reruns_only_unsuccessful_steps(tmp_path: Path) -> None:
    executed: list[str] = []
    fail_analyze_once = [True]

    def executor(step: WorkflowStep, inputs: dict) -> dict:
        executed.append(step.step_id)
        if step.step_id == "analyze" and fail_analyze_once[0]:
            fail_analyze_once[0] = False
            raise RuntimeError("transient")
        return {"n": len(executed)}

    runner = WorkflowRunner(executor, approval=lambda s: True)
    run = runner.execute(_plan())
    assert run.status is WorkflowStatus.FAILED
    path = run.save(tmp_path / "run.json")
    assert path.exists()

    reloaded = WorkflowRun.load(path)
    executed.clear()
    resumed = runner.resume(reloaded)
    assert resumed.status is WorkflowStatus.COMPLETED
    assert executed == ["analyze", "report"]  # collect came from checkpoint
    assert resumed.outcomes["collect"].output == {"n": 1}


def test_cancelled_before_step() -> None:
    run = WorkflowRunner(lambda s, i: {}, cancelled=lambda: True).execute(_plan())
    assert run.status is WorkflowStatus.CANCELLED
    assert all(o.status is StepStatus.CANCELLED for o in run.outcomes.values())


def test_plan_validation_rejects_bad_plans() -> None:
    with pytest.raises(WorkflowError):
        WorkflowPlan(workflow_id="x", steps=[]).validate()
    with pytest.raises(WorkflowError):
        WorkflowPlan(
            workflow_id="x",
            steps=[WorkflowStep("a", "s"), WorkflowStep("a", "t")],
        ).validate()
    with pytest.raises(WorkflowError):
        WorkflowPlan(workflow_id=" ", steps=[WorkflowStep("a", "s")]).validate()


def test_load_plan_from_file(tmp_path: Path) -> None:
    p = tmp_path / "plan.json"
    p.write_text(json.dumps(_plan().to_dict()), encoding="utf-8")
    plan = load_plan(p)
    assert plan.workflow_id == "weekly-review"
    assert len(plan.steps) == 3
