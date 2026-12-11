"""Vault skill search: local FTS5 index over the private-vault skill library.

Design notes (personal workbench, no market, no server):
- Index source of truth: docs/vault-skills-index.json (weekly vault sync).
- Content: each skill's SKILL.md frontmatter + truncated body.
- Tokenizer: SQLite FTS5 ``trigram`` — substring matching that works for CJK
  without a segmentation dictionary. Queries shorter than 3 characters fall
  back to LIKE filtering (trigram cannot index < 3 chars).
- Optional embedding backend is a Protocol; hybrid ranking uses RRF. The
  default backend is FTS5 only — no model, no network, no API key required.
"""

from __future__ import annotations

from .engine import (
    Embedder,
    SearchHit,
    VaultSearchIndex,
    build_index,
    rrf_fuse,
)

__all__ = ["Embedder", "SearchHit", "VaultSearchIndex", "build_index", "rrf_fuse"]
