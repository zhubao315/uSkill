"""FTS5 (trigram) search engine for the personal vault skill library."""

from __future__ import annotations

import json
import re
import sqlite3
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

MAX_BODY_CHARS = 4000
_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class SearchHit:
    """One ranked search result."""

    path: str
    name: str
    title: str
    category: str
    score: float
    matched_by: str  # "fts" | "like" | "rrf"
    snippet: str = ""


class Embedder(Protocol):
    """Optional embedding backend. Implementations must be offline-testable
    via injection; the default engine never calls one."""

    def embed(self, texts: Sequence[str]) -> list[list[float]]: ...


def _frontmatter_field(text: str, key: str) -> str:
    match = re.search(rf"^{key}:\s*[\"']?(.*?)[\"']?\s*$", text, re.MULTILINE)
    return match.group(1).strip() if match else ""


def _load_skill_body(skill_path: Path) -> str:
    skill_md = skill_path / "SKILL.md"
    if not skill_md.is_file():
        return ""
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    # Drop the YAML frontmatter block, keep the body.
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4 :]
    return text[:MAX_BODY_CHARS]


def _connect(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def _ensure_schema(conn: sqlite3.Connection) -> None:
    conn.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)")
    row = conn.execute("SELECT value FROM meta WHERE key='schema_version'").fetchone()
    if row is None:
        conn.executescript(
            """
            CREATE VIRTUAL TABLE skills_fts USING fts5(
                path UNINDEXED, name, title, category, description, body,
                tokenize='trigram'
            );
            CREATE TABLE skills_meta (
                path TEXT PRIMARY KEY,
                name TEXT, title TEXT, category TEXT, description TEXT
            );
            """
        )
        conn.execute(
            "INSERT INTO meta (key, value) VALUES ('schema_version', ?)",
            (str(_SCHEMA_VERSION),),
        )
    elif int(row[0]) != _SCHEMA_VERSION:
        raise RuntimeError(
            f"vault-search index schema {row[0]} != {_SCHEMA_VERSION}; run --rebuild"
        )


def build_index(
    index_json: Path,
    skills_root: Path,
    db_path: Path,
    *,
    rebuild: bool = False,
) -> int:
    """(Re)build the FTS5 index from the vault index + skill files.

    Returns the number of skills indexed. Skills whose files are missing are
    reported honestly in the return value's docstring contract: they are
    skipped and counted as 0 contribution (never fabricated).
    """
    data = json.loads(index_json.read_text(encoding="utf-8"))
    entries = data.get("skills", [])
    conn = _connect(db_path)
    try:
        _ensure_schema(conn)
        if rebuild:
            conn.execute("DELETE FROM skills_fts")
            conn.execute("DELETE FROM skills_meta")
        indexed = 0
        for entry in entries:
            rel = entry.get("path", "")
            if not rel:
                continue
            skill_dir = skills_root / rel
            body = _load_skill_body(skill_dir)
            if not body and not (skill_dir / "SKILL.md").is_file():
                continue  # missing content: skip, do not fabricate
            name = entry.get("name") or _frontmatter_field(body, "name")
            title = entry.get("title") or _frontmatter_field(body, "description")
            description = title
            category = entry.get("category", "")
            conn.execute("DELETE FROM skills_meta WHERE path=?", (rel,))
            conn.execute(
                "INSERT INTO skills_meta (path, name, title, category, description)"
                " VALUES (?,?,?,?,?)",
                (rel, name, title, category, description),
            )
            # idempotent per-path upsert: never accumulate duplicate FTS rows
            conn.execute("DELETE FROM skills_fts WHERE path=?", (rel,))
            conn.execute(
                "INSERT INTO skills_fts"
                " (path, name, title, category, description, body)"
                " VALUES (?,?,?,?,?,?)",
                (rel, name, title, category, description, body),
            )
            indexed += 1
        conn.execute(
            "INSERT OR REPLACE INTO meta (key, value) VALUES ('indexed_count', ?)",
            (str(indexed),),
        )
        conn.commit()
        return indexed
    finally:
        conn.close()


def _fts_query(conn: sqlite3.Connection, query: str, limit: int) -> list[SearchHit]:
    # trigram tokenizer: MATCH needs >= 3 chars; snippet via snippet()
    rows = conn.execute(
        """
        SELECT m.path, m.name, m.title, m.category,
               bm25(skills_fts) AS rank,
               snippet(skills_fts, 5, '', '', ' … ', 12) AS snip
        FROM skills_fts
        JOIN skills_meta m ON m.path = skills_fts.path
        WHERE skills_fts MATCH ?
        ORDER BY rank
        LIMIT ?
        """,
        (f'"{query}"', limit),
    ).fetchall()
    return [
        SearchHit(
            path=r[0],
            name=r[1],
            title=r[2],
            category=r[3],
            score=round(-r[4], 4),
            matched_by="fts",
            snippet=(r[5] or "").strip(),
        )
        for r in rows
    ]


def _like_query(
    conn: sqlite3.Connection, query: str, limit: int, category: str | None
) -> list[SearchHit]:
    sql = (
        "SELECT path, name, title, category FROM skills_meta"
        " WHERE title LIKE ? OR description LIKE ? OR name LIKE ?"
    )
    params: list[object] = [f"%{query}%"] * 3
    if category:
        sql += " AND category = ?"
        params.append(category)
    sql += " LIMIT ?"
    params.append(limit)
    rows = conn.execute(sql, params).fetchall()
    return [
        SearchHit(
            path=r[0],
            name=r[1],
            title=r[2],
            category=r[3],
            score=0.0,
            matched_by="like",
        )
        for r in rows
    ]


def rrf_fuse(*ranked: Sequence[SearchHit], k: int = 60) -> list[SearchHit]:
    """Reciprocal Rank Fusion over multiple ranked lists (default k=60)."""
    scores: dict[str, float] = {}
    hits: dict[str, SearchHit] = {}
    for lst in ranked:
        for rank, hit in enumerate(lst):
            scores[hit.path] = scores.get(hit.path, 0.0) + 1.0 / (k + rank + 1)
            hits.setdefault(hit.path, hit)
    fused = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    return [
        SearchHit(
            path=p,
            name=hits[p].name,
            title=hits[p].title,
            category=hits[p].category,
            score=round(s, 6),
            matched_by="rrf",
            snippet=hits[p].snippet,
        )
        for p, s in fused
    ]


class VaultSearchIndex:
    """Query facade. Default backend is FTS5-only; pass an Embedder later
    for hybrid RRF ranking (the fusion itself is implemented and tested)."""

    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        if not self.db_path.is_file():
            raise FileNotFoundError(
                f"vault-search index not found at {db_path}; run `uskills find --rebuild`"
            )

    def search(
        self,
        query: str,
        *,
        limit: int = 20,
        category: str | None = None,
        embedder: Embedder | None = None,
    ) -> list[SearchHit]:
        query = query.strip()
        if not query:
            return []
        conn = sqlite3.connect(self.db_path)
        try:
            if len(query) >= 3:
                fts_hits = _fts_query(conn, query, limit * 3)
                if category:
                    fts_hits = [h for h in fts_hits if h.category == category]
                fts_hits = fts_hits[:limit]
                if embedder is not None:
                    # Hybrid path: fuse FTS ranks with the embedder's ranking.
                    # The embedder is injected; no network calls happen here.
                    vec_hits = self._embedder_hits(embedder, query, limit * 3, category)
                    return rrf_fuse(fts_hits, vec_hits)[:limit]
                return fts_hits
            return _like_query(conn, query, limit, category)
        finally:
            conn.close()

    def _embedder_hits(
        self,
        embedder: Embedder,
        query: str,
        limit: int,
        category: str | None,
    ) -> list[SearchHit]:
        conn = sqlite3.connect(self.db_path)
        try:
            sql = "SELECT path, name, title, category FROM skills_meta"
            params: list[object] = []
            if category:
                sql += " WHERE category = ?"
                params.append(category)
            rows = conn.execute(sql, params).fetchall()
        finally:
            conn.close()
        corpus = [f"{r[2]} {r[1]}" for r in rows]
        vectors = embedder.embed([query, *corpus])
        qv = vectors[0]
        scored = []
        for row, vec in zip(rows, vectors[1:], strict=False):
            score = _cosine(qv, vec)
            scored.append((score, row))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [
            SearchHit(
                path=r[0],
                name=r[1],
                title=r[2],
                category=r[3],
                score=round(s, 6),
                matched_by="embed",
            )
            for s, r in scored[:limit]
        ]


def _cosine(a: Sequence[float], b: Sequence[float]) -> float:
    if not a or len(a) != len(b):
        return 0.0
    dot = 0.0
    for x, y in zip(a, b, strict=False):
        dot += float(x) * float(y)
    na = sum(float(x) * float(x) for x in a) ** 0.5
    nb = sum(float(y) * float(y) for y in b) ** 0.5
    if na == 0 or nb == 0:
        return 0.0
    return float(dot / (na * nb))
