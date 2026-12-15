"""Permission policy and governance primitives for uSkill Runtime."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from ..errors import PermissionDeniedError


class Permission(StrEnum):
    """Coarse permission classes enforced by the runtime."""

    read = "read"
    write = "write"
    network = "network"
    shell = "shell"
    sensitive_data = "sensitive_data"


class AccessTier(StrEnum):
    """Four-tier operation risk model (evolution R3, additive to Permission).

    Permission answers *what resource class* an operation touches;
    AccessTier answers *how much a workflow step may change*. Tiers are
    declared per tool/step and enforced together with PermissionPolicy:
    a tier that requires approval never runs without an explicit grant.
    """

    read_only = "read_only"
    write_with_approval = "write_with_approval"
    privileged = "privileged"
    destructive = "destructive"


#: Tiers that must never execute without an explicit approval decision.
APPROVAL_REQUIRED_TIERS = frozenset(
    {
        AccessTier.write_with_approval,
        AccessTier.privileged,
        AccessTier.destructive,
    }
)


def requires_approval(tier: AccessTier | str) -> bool:
    """True when a tier may not execute without explicit approval."""
    return AccessTier(tier) in APPROVAL_REQUIRED_TIERS


@dataclass
class PermissionPolicy:
    """Least-privilege permission allowlist enforced at runtime.

    Skill YAML text is never a security boundary: even if a skill claims
    it may do something, the runtime refuses unless the permission is in
    this policy.
    """

    allow: set[Permission] = field(default_factory=lambda: {Permission.read})

    def check(self, permission: Permission | str) -> None:
        perm = Permission(permission)
        if perm not in self.allow:
            raise PermissionDeniedError(
                f"permission {perm.value!r} is not allowed by the runtime policy "
                f"(allowed: {sorted(p.value for p in self.allow)})"
            )

    def grants(self, permission: Permission | str) -> bool:
        try:
            self.check(permission)
            return True
        except PermissionDeniedError:
            return False


__all__ = [
    "Permission",
    "PermissionPolicy",
    "AccessTier",
    "APPROVAL_REQUIRED_TIERS",
    "requires_approval",
]
