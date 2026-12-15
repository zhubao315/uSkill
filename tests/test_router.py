"""Tests for the deterministic Task Router (evolution R3)."""

from __future__ import annotations

from core.uskills.registry import SkillRecord
from core.uskills.router import TaskRouter, tokenize


def _record(skill_id: str, name: str, description: str = "", **kw) -> SkillRecord:
    return SkillRecord(
        skill_id=skill_id,
        name=name,
        description=description,
        format="agent-skill",
        path=f"skills/{skill_id}",
        **kw,
    )


RECORDS = [
    _record(
        "running-coach",
        "跑步训练复盘",
        "分析配速距离心率与训练分布",
        tags=["running", "coros"],
        category="MEASURE",
    ),
    _record(
        "health-insight",
        "健康趋势洞察",
        "睡眠 HRV 静息心率恢复分析",
        tags=["health", "recovery"],
        category="MEASURE",
    ),
    _record(
        "seo-growth",
        "SEO Growth Master",
        "search engine optimization and content strategy",
        tags=["seo", "geo"],
        category="BUILD",
    ),
    _record(
        "memoir-helper", "人生记忆整理", "时间线 人物 故事编排", tags=["memory"], category="CREATE"
    ),
]


def test_tokenize_latin_and_cjk() -> None:
    tokens = tokenize("Review SEO 跑步")
    assert "seo" in tokens and "review" in tokens
    assert "跑步" in tokens  # full run (2 chars)


def test_routes_by_name_and_tags_with_reasons() -> None:
    router = TaskRouter(RECORDS)
    result = router.route("帮我做跑步训练复盘")
    assert not result.fallback
    top = result.matches[0]
    assert top.skill_id == "running-coach"
    assert any("name" in r for r in top.reasons), "reasons must explain the match"
    assert top.score >= 5.0


def test_english_tag_match() -> None:
    router = TaskRouter(RECORDS)
    result = router.route("improve my seo strategy")
    assert result.matches[0].skill_id == "seo-growth"
    assert any("tag" in r for r in result.matches[0].reasons)


def test_no_match_is_honest_fallback() -> None:
    router = TaskRouter(RECORDS)
    result = router.route("quantum blockchain weather prediction")
    assert result.fallback
    assert result.matches == []


def test_deterministic_ordering_and_limit() -> None:
    router = TaskRouter(RECORDS)
    first = router.route("健康 恢复 数据")
    second = TaskRouter(list(reversed(RECORDS))).route("健康 恢复 数据")
    assert [m.skill_id for m in first.matches] == [m.skill_id for m in second.matches]
    limited = router.route("数据 分析 训练", limit=1)
    assert len(limited.matches) <= 1


def test_to_dict_roundtrip_shape() -> None:
    router = TaskRouter(RECORDS)
    payload = router.route("跑步").to_dict()
    assert payload["query"] == "跑步"
    assert isinstance(payload["matches"], list)
    assert {"skill_id", "name", "score", "reasons"} <= set(payload["matches"][0])


def test_description_only_weak_hit_below_threshold() -> None:
    # A single generic description token must not clear the threshold alone.
    records = [_record("generic", "工具", "使用帮助文档")]
    router = TaskRouter(records, threshold=2.0)
    result = router.route("帮助")
    assert result.fallback
