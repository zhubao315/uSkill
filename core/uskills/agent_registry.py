"""Agent registry: declarative registration of agent capabilities.

Evolution R3 (Agent First). A *skill* is a portable capability; an *agent*
is an entry that declares which capabilities, runtimes and data boundaries
it exposes. This module is the uSkill-side single source for agent
declarations; portals (e.g. the main-site Agent Hub) may sync from it, but
never invent statuses: ``verification_status`` uses the ecosystem audit
vocabulary and defaults to the weakest honest value (DOCUMENTED).

Validation is strict and offline: ids must be stable slugs, duplicates are
rejected, and unknown verification statuses fail loudly instead of being
silently accepted.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .errors import USkillError

_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

#: Ecosystem audit vocabulary (see reports/evolution/audit/ECOSYSTEM_AUDIT.md).
VERIFICATION_STATUSES = frozenset(
    {
        "VERIFIED",
        "CODE_DERIVED",
        "DOCUMENTED",
        "ASSUMED",
        "PENDING",
        "BLOCKED",
        "NOT_TESTED",
        "NOT_APPLICABLE",
    }
)

MATURITY_LEVELS = frozenset({"L0", "L1", "L2", "L3", "L4"})


class AgentRegistryError(USkillError):
    """Raised for invalid agent declarations."""


@dataclass
class AgentRecord:
    """One declared agent capability entry."""

    id: str
    name: str
    description: str = ""
    capabilities: list[str] = field(default_factory=list)
    repository: str = ""
    runtime: str = ""
    permissions: str = "readonly"
    data_sensitivity: str = "PUBLIC"
    maturity_level: str = "L0"
    verification_status: str = "DOCUMENTED"
    version: str = ""
    last_verified: str = ""
    status_note: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "capabilities": list(self.capabilities),
            "repository": self.repository,
            "runtime": self.runtime,
            "permissions": self.permissions,
            "data_sensitivity": self.data_sensitivity,
            "maturity_level": self.maturity_level,
            "verification_status": self.verification_status,
            "version": self.version,
            "last_verified": self.last_verified,
            "status_note": self.status_note,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AgentRecord:
        record_id = str(data.get("id", "")).strip()
        name = str(data.get("name", "")).strip()
        if not record_id:
            raise AgentRegistryError("agent record requires a non-empty id")
        if not _ID_RE.match(record_id):
            raise AgentRegistryError(f"agent id {record_id!r} must match {_ID_RE.pattern}")
        if not name:
            raise AgentRegistryError(f"agent {record_id!r} requires a non-empty name")
        status = str(data.get("verification_status", "DOCUMENTED")).upper()
        if status not in VERIFICATION_STATUSES:
            raise AgentRegistryError(
                f"agent {record_id!r}: verification_status {status!r} not in audit vocabulary"
            )
        maturity = str(data.get("maturity_level", "L0")).upper()
        if maturity not in MATURITY_LEVELS:
            raise AgentRegistryError(
                f"agent {record_id!r}: maturity_level {maturity!r} not in L0-L4"
            )
        capabilities = data.get("capabilities") or []
        if not isinstance(capabilities, list) or not all(isinstance(c, str) for c in capabilities):
            raise AgentRegistryError(f"agent {record_id!r}: capabilities must be a list of strings")
        return cls(
            id=record_id,
            name=name,
            description=str(data.get("description", "")),
            capabilities=[str(c) for c in capabilities],
            repository=str(data.get("repository", "")),
            runtime=str(data.get("runtime", "")),
            permissions=str(data.get("permissions", "readonly")),
            data_sensitivity=str(data.get("data_sensitivity", "PUBLIC")).upper(),
            maturity_level=maturity,
            verification_status=status,
            version=str(data.get("version", "")),
            last_verified=str(data.get("last_verified", "")),
            status_note=str(data.get("status_note", "")),
        )


class AgentRegistry:
    """In-memory registry of validated agent declarations."""

    def __init__(self, records: Iterable[AgentRecord] = ()) -> None:
        self._records: dict[str, AgentRecord] = {}
        for record in records:
            self.add(record)

    @classmethod
    def from_file(cls, path: str | Path) -> AgentRegistry:
        """Load from a JSON file: either ``[ {...}, ... ]`` or ``{"agents": [...]}``."""
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        items = data.get("agents", data) if isinstance(data, dict) else data
        if not isinstance(items, list):
            raise AgentRegistryError("agent registry file must contain a list or {agents: [...]}")
        return cls(AgentRecord.from_dict(item) for item in items)

    def add(self, record: AgentRecord) -> None:
        if record.id in self._records:
            raise AgentRegistryError(f"duplicate agent id: {record.id}")
        self._records[record.id] = record

    def get(self, agent_id: str) -> AgentRecord | None:
        return self._records.get(agent_id)

    def all(self) -> list[AgentRecord]:
        return sorted(self._records.values(), key=lambda r: r.id)

    def __len__(self) -> int:
        return len(self._records)

    def search(self, query: str, *, limit: int = 10) -> list[AgentRecord]:
        """Simple deterministic discovery over name/capabilities/description."""
        from .router import tokenize

        q_tokens = tokenize(query)
        scored: list[tuple[int, str, AgentRecord]] = []
        for record in self._records.values():
            haystack = tokenize(" ".join([record.name, record.description, *record.capabilities]))
            overlap = len(haystack & q_tokens)
            if overlap:
                scored.append((-overlap, record.id, record))
        scored.sort()
        return [record for _, _, record in scored[: max(1, limit)]]


__all__ = [
    "AgentRecord",
    "AgentRegistry",
    "AgentRegistryError",
    "VERIFICATION_STATUSES",
    "MATURITY_LEVELS",
]
