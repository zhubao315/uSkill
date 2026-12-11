#!/usr/bin/env python3
"""Generate the vault-search golden set (query -> expected skill path).

Deterministic: picks up to 30 skills spread across categories (sorted, every
Nth), and derives the query from a distinctive slice of the skill title.
Queries are title substrings, so a correct trigram index must recall them;
this guards the *index and query pipeline*, not semantic quality (semantic
relevance remains a human judgment — see docs).

Output: evals/datasets/vault-search-golden.json
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "vault-skills-index.json"
OUT = ROOT / "evals" / "datasets" / "vault-search-golden.json"


def query_from_title(title: str) -> str | None:
    """A distinctive CJK/alnum slice of the title, >= 4 chars."""
    cleaned = re.sub(r"[^\w\u4e00-\u9fff]+", " ", title).strip()
    if not cleaned:
        return None
    # prefer the first CJK run of >= 4 chars, else first token >= 4 chars
    for token in cleaned.split():
        cjk = re.findall(r"[\u4e00-\u9fff]{4,}", token)
        if cjk:
            return cjk[0]
    for token in cleaned.split():
        if len(token) >= 5:
            return token[:8]
    return None


def main() -> int:
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    by_category: dict[str, list[dict]] = {}
    for entry in data["skills"]:
        by_category.setdefault(entry.get("category", "?"), []).append(entry)
    cases = []
    for category in sorted(by_category):
        entries = sorted(by_category[category], key=lambda e: e["path"])
        step = max(1, len(entries) // 3)  # up to 3 per category
        for entry in entries[::step][:3]:
            q = query_from_title(entry.get("title", ""))
            if q:
                cases.append(
                    {
                        "query": q,
                        "expected_path": entry["path"],
                        "category": category,
                        "note": "query derived from title; index recall guard",
                    }
                )
    OUT.write_text(
        json.dumps(
            {
                "_meta": {
                    "generated_by": "scripts/make-vault-search-golden.py",
                    "kind": "index-recall guard (title substrings), not semantic quality",
                    "cases": len(cases),
                },
                "cases": cases,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote {len(cases)} golden cases -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
