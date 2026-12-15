"""Task records for the Gateway (v1: routing-only, persisted for readback).

A Task is *not* a run: v1 never executes skills through the Gateway. Tasks
capture the routed intent (TaskRouter matches), the submitting principal and
an audit trail, so a future executor can pick them up with full provenance.
"""

from __future__ import annotations

import json
import secrets
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


@dataclass
class TaskRecord:
    task_id: str
    query: str
    principal_id: str
    matches: list[dict[str, Any]]
    status: str = "ROUTED"  # ROUTED | EXECUTION_PENDING (future) | REJECTED
    created_at: str = field(default_factory=_now)
    note: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "task_id": self.task_id,
            "query": self.query,
            "principal_id": self.principal_id,
            "status": self.status,
            "matches": self.matches,
            "created_at": self.created_at,
            "note": self.note,
            "execution": "NOT_STARTED",  # honesty: v1 gateway is routing-only
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskRecord:
        return cls(
            task_id=data["task_id"],
            query=data["query"],
            principal_id=data.get("principal_id", ""),
            matches=data.get("matches", []),
            status=data.get("status", "ROUTED"),
            created_at=data.get("created_at", ""),
            note=data.get("note", ""),
        )


class TaskStore:
    """Filesystem-backed task store (one JSON file per task)."""

    def __init__(self, root: str | Path) -> None:
        self._root = Path(root)
        self._root.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def new_task_id() -> str:
        return f"task-{time.strftime('%Y%m%d%H%M%S')}-{secrets.token_hex(4)}"

    def save(self, record: TaskRecord) -> Path:
        path = self._root / f"{record.task_id}.json"
        path.write_text(
            json.dumps(record.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return path

    def load(self, task_id: str) -> TaskRecord | None:
        path = self._root / f"{task_id}.json"
        if not path.is_file():
            return None
        return TaskRecord.from_dict(json.loads(path.read_text(encoding="utf-8")))

    def list_tasks(self, *, limit: int = 50) -> list[TaskRecord]:
        paths = sorted(self._root.glob("task-*.json"), reverse=True)[:limit]
        out: list[TaskRecord] = []
        for p in paths:
            try:
                out.append(TaskRecord.from_dict(json.loads(p.read_text(encoding="utf-8"))))
            except (json.JSONDecodeError, KeyError):
                continue  # a corrupt record must not break the listing
        return out
