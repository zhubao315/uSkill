"""Vault-search tests: golden-set recall, category filter, short-query LIKE
fallback, RRF fusion with an injected fake embedder (no network, no model)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from core.uskills.vault_search import VaultSearchIndex, build_index, rrf_fuse
from core.uskills.vault_search.engine import SearchHit

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = ROOT / "evals" / "datasets" / "vault-search-golden.json"
INDEX_JSON = ROOT / "docs" / "vault-skills-index.json"
SKILLS_ROOT = ROOT / "docs" / "skills-from-vault"


@pytest.fixture(scope="module")
def indexed_db(tmp_path_factory):
    db = tmp_path_factory.mktemp("vault") / "vault-search.sqlite3"
    count = build_index(INDEX_JSON, SKILLS_ROOT, db)
    assert count > 500, f"expected the vault library to index, got {count}"
    return db


def test_golden_recall_at_least_80_percent(indexed_db):
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    engine = VaultSearchIndex(indexed_db)
    hits_total = 0
    recalled = 0
    misses = []
    for case in golden["cases"]:
        hits = engine.search(case["query"], limit=20)
        hits_total += 1
        if any(h.path == case["expected_path"] for h in hits):
            recalled += 1
        else:
            misses.append((case["query"], case["expected_path"]))
    recall = recalled / hits_total if hits_total else 0.0
    assert recall >= 0.8, f"golden recall {recall:.0%} < 80%; misses: {misses[:5]}"


def test_category_filter(indexed_db):
    engine = VaultSearchIndex(indexed_db)
    hits = engine.search("uskill", limit=50, category="s5")
    assert hits, "expected some s5 hits"
    assert all(h.category == "s5" for h in hits)


def test_short_query_falls_back_to_like(indexed_db):
    engine = VaultSearchIndex(indexed_db)
    # 2 chars: trigram cannot match, LIKE fallback must still work
    hits = engine.search("AI", limit=10)
    assert isinstance(hits, list)
    for h in hits:
        assert h.matched_by == "like"


def test_empty_query_returns_empty(indexed_db):
    engine = VaultSearchIndex(indexed_db)
    assert engine.search("   ") == []


def test_missing_index_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        VaultSearchIndex(tmp_path / "nope.sqlite3")


class FakeEmbedder:
    """Deterministic bag-of-chars embedder; proves fusion plumbing only."""

    def embed(self, texts):
        return [[float(len(set(t))) + (i * 0.001) for i in range(8)] for t in texts]


def test_rrf_fusion_with_fake_embedder(indexed_db):
    engine = VaultSearchIndex(indexed_db)
    fused = engine.search("知识管理", limit=10, embedder=FakeEmbedder())
    assert fused
    assert all(h.matched_by == "rrf" for h in fused)
    scores = [h.score for h in fused]
    assert scores == sorted(scores, reverse=True)


def test_rrf_fuse_pure():
    a = [
        SearchHit("p1", "n", "t1", "c", 1.0, "fts"),
        SearchHit("p2", "n", "t2", "c", 0.9, "fts"),
    ]
    b = [
        SearchHit("p2", "n", "t2", "c", 1.0, "embed"),
        SearchHit("p3", "n", "t3", "c", 0.8, "embed"),
    ]
    fused = rrf_fuse(a, b)
    # p2 appears in both lists -> ranked first
    assert fused[0].path == "p2"
    assert {h.path for h in fused} == {"p1", "p2", "p3"}


def test_rebuild_is_idempotent(indexed_db):
    once = build_index(INDEX_JSON, SKILLS_ROOT, indexed_db, rebuild=False)
    twice = build_index(INDEX_JSON, SKILLS_ROOT, indexed_db, rebuild=False)
    assert once == twice, "re-running build without --rebuild must not duplicate rows"
    rebuilt = build_index(INDEX_JSON, SKILLS_ROOT, indexed_db, rebuild=True)
    assert rebuilt == twice
    engine = VaultSearchIndex(indexed_db)
    hits = engine.search("知识管理", limit=200)
    paths = [h.path for h in hits]
    assert len(paths) == len(set(paths)), "search results must not contain duplicates"
