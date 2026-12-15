"""Task Router: deterministic, explainable intent → skill matching.

Evolution R3 (Agent First). Design rules from the ecosystem contract:

- Deterministic first: pure-Python token scoring, no model calls, no network.
  Complex/ambiguous tasks may later be escalated to a model-assisted router
  by the caller; this module never pretends to understand beyond its rules.
- Explainable: every match carries ``reasons`` naming the exact keywords and
  weights that produced the score, so routing decisions are auditable.
- Honest empty results: when nothing clears the threshold the result is
  flagged ``fallback`` instead of silently returning the nearest guess.

Scoring model (per record):
  name token hit        +5.0   (identity is the strongest signal)
  tag hit               +3.0
  category/domain hit   +2.0
  description token     +1.0
Latin text is tokenized on word boundaries; CJK text is tokenized into
character bigrams (plus full runs), which keeps matching deterministic
without a segmentation dependency.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field

from .registry import SkillRecord

_LATIN_RE = re.compile(r"[a-z0-9]+")
_CJK_RE = re.compile(r"[\u4e00-\u9fff]+")

WEIGHT_NAME = 5.0
WEIGHT_TAG = 3.0
WEIGHT_TAXONOMY = 2.0
WEIGHT_DESCRIPTION = 1.0

#: Minimum total score for a match to be reported.
DEFAULT_THRESHOLD = 2.0


def tokenize(text: str) -> set[str]:
    """Deterministic token set: Latin words + CJK runs and character bigrams."""
    lowered = text.lower()
    tokens = set(_LATIN_RE.findall(lowered))
    for run in _CJK_RE.findall(lowered):
        if len(run) >= 2:
            tokens.update(run[i : i + 2] for i in range(len(run) - 1))
        else:
            tokens.add(run)
    return tokens


@dataclass
class RouteMatch:
    """One explainable routing decision."""

    skill_id: str
    name: str
    score: float
    reasons: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "skill_id": self.skill_id,
            "name": self.name,
            "score": self.score,
            "reasons": list(self.reasons),
        }


@dataclass
class RouteResult:
    query: str
    matches: list[RouteMatch]
    threshold: float

    @property
    def fallback(self) -> bool:
        """True when no skill cleared the threshold (honest empty result)."""
        return not self.matches

    def to_dict(self) -> dict[str, object]:
        return {
            "query": self.query,
            "threshold": self.threshold,
            "fallback": self.fallback,
            "matches": [m.to_dict() for m in self.matches],
        }


class TaskRouter:
    """Route a free-text task to skill records using deterministic scoring."""

    def __init__(
        self,
        records: Iterable[SkillRecord],
        *,
        threshold: float = DEFAULT_THRESHOLD,
    ) -> None:
        self._records = list(records)
        self.threshold = threshold

    def route(self, query: str, *, limit: int = 5) -> RouteResult:
        q_tokens = tokenize(query)
        matches: list[RouteMatch] = []
        for record in self._records:
            score, reasons = self._score(record, q_tokens, query.lower())
            if score >= self.threshold:
                matches.append(
                    RouteMatch(
                        skill_id=record.skill_id,
                        name=record.name,
                        score=round(score, 2),
                        reasons=reasons,
                    )
                )
        # Deterministic ordering: score desc, then skill_id asc.
        matches.sort(key=lambda m: (-m.score, m.skill_id))
        return RouteResult(query=query, matches=matches[: max(1, limit)], threshold=self.threshold)

    def _score(
        self, record: SkillRecord, q_tokens: set[str], query_lower: str
    ) -> tuple[float, list[str]]:
        score = 0.0
        reasons: list[str] = []

        def hit(weight: float, label: str, keyword: str) -> None:
            nonlocal score
            score += weight
            reasons.append(f"{label} {keyword!r} (+{weight})")

        # Identity: every word of the skill name appearing in the query.
        name_tokens = tokenize(record.name)
        if name_tokens and name_tokens & q_tokens:
            shared = sorted(name_tokens & q_tokens)
            hit(WEIGHT_NAME, "name", ",".join(shared))
        elif len(record.name) >= 4 and record.name.lower() in query_lower:
            hit(WEIGHT_NAME, "name-substring", record.name)

        for tag in record.tags:
            tag_tokens = tokenize(tag)
            if tag_tokens and tag_tokens & q_tokens:
                hit(WEIGHT_TAG, "tag", tag)

        for taxonomy in (record.category, record.domain):
            if taxonomy:
                tax_tokens = tokenize(taxonomy)
                if tax_tokens and tax_tokens & q_tokens:
                    hit(WEIGHT_TAXONOMY, taxonomy_label(record, taxonomy), taxonomy)

        desc_tokens = tokenize(record.description)
        shared_desc = sorted((desc_tokens & q_tokens) - name_tokens)
        if shared_desc:
            # Diminishing returns: repeated description hits must not drown
            # identity signals. Cap the description contribution.
            hit(
                min(WEIGHT_DESCRIPTION * len(shared_desc), 3.0),
                "description",
                ",".join(shared_desc[:5]),
            )

        return score, reasons


def taxonomy_label(record: SkillRecord, value: str) -> str:
    return "category" if record.category and value == record.category else "domain"


__all__ = [
    "TaskRouter",
    "RouteMatch",
    "RouteResult",
    "tokenize",
    "DEFAULT_THRESHOLD",
    "WEIGHT_NAME",
    "WEIGHT_TAG",
    "WEIGHT_TAXONOMY",
    "WEIGHT_DESCRIPTION",
]
