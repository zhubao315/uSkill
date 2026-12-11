#!/usr/bin/env python3
"""Batch-validate every Agent Skill package under docs/skills-from-vault.

`uskills validate <dir>` only walks YAML skill files; the vault library is
SKILL.md packages, so this script iterates directories and calls
``validate_agent_skill`` per package. Used by scripts/check-sync-quality.sh
and the weekly sync workflow (report-only, never fixes or pushes).

Exit code: 0 = all valid, 1 = at least one invalid package.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAULT_ROOT = ROOT / "docs" / "skills-from-vault"
REPORT = ROOT / "evals" / "reports" / "vault-quality.json"


def main() -> int:
    if not VAULT_ROOT.is_dir():
        print(f"vault root missing: {VAULT_ROOT}", file=sys.stderr)
        return 1

    from core.uskills.agentskills import validate_agent_skill

    packages = sorted(p for p in VAULT_ROOT.rglob("SKILL.md") if p.parent != VAULT_ROOT)
    invalid: list[dict[str, object]] = []
    for skill_md in packages:
        ok, issues = validate_agent_skill(skill_md.parent)
        if not ok:
            invalid.append(
                {"path": str(skill_md.parent.relative_to(VAULT_ROOT)), "issues": issues[:5]}
            )

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(
        json.dumps(
            {
                "total": len(packages),
                "invalid": len(invalid),
                "invalid_detail": invalid[:50],
                "caveat": "structural validation of SKILL.md packages; semantic quality is not measured",
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"vault-quality: {len(packages) - len(invalid)}/{len(packages)} packages valid")
    for item in invalid[:10]:
        print(f"  INVALID {item['path']}: {item['issues']}")
    if len(invalid) > 10:
        print(f"  ... and {len(invalid) - 10} more (see {REPORT.relative_to(ROOT)})")
    return 1 if invalid else 0


if __name__ == "__main__":
    raise SystemExit(main())
