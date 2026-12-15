"""Tests for the Agent registry and R3 governance/MCP additions."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from adapters.mcp_bridge import register_mcp_tool
from core.uskills.agent_registry import (
    AgentRecord,
    AgentRegistry,
    AgentRegistryError,
)
from core.uskills.governance.policy import (
    APPROVAL_REQUIRED_TIERS,
    AccessTier,
    requires_approval,
)
from core.uskills.runtime.tools import ToolRegistry

# ---------- AgentRecord validation ----------


def test_agent_record_defaults_are_weakest_honest() -> None:
    record = AgentRecord.from_dict({"id": "demo", "name": "Demo"})
    assert record.verification_status == "DOCUMENTED"
    assert record.maturity_level == "L0"


def test_agent_record_rejects_bad_id_and_status() -> None:
    with pytest.raises(AgentRegistryError):
        AgentRecord.from_dict({"id": "Bad Id!", "name": "x"})
    with pytest.raises(AgentRegistryError):
        AgentRecord.from_dict({"id": "a", "name": "x", "verification_status": "PROVEN"})
    with pytest.raises(AgentRegistryError):
        AgentRecord.from_dict({"id": "a", "name": "x", "maturity_level": "L9"})
    with pytest.raises(AgentRegistryError):
        AgentRecord.from_dict({"name": "no id"})


def test_registry_rejects_duplicates_and_searches() -> None:
    registry = AgentRegistry(
        [
            AgentRecord.from_dict(
                {
                    "id": "active-life",
                    "name": "Active Life Insight",
                    "capabilities": ["跑步分析", "健康趋势"],
                }
            ),
            AgentRecord.from_dict(
                {"id": "knowledge", "name": "Knowledge", "capabilities": ["知识检索"]}
            ),
        ]
    )
    with pytest.raises(AgentRegistryError):
        registry.add(AgentRecord(id="active-life", name="dup"))
    hits = registry.search("跑步 分析")
    assert hits and hits[0].id == "active-life"


def test_registry_from_file_both_shapes(tmp_path: Path) -> None:
    wrapped = tmp_path / "wrapped.json"
    wrapped.write_text(json.dumps({"agents": [{"id": "a", "name": "A"}]}), encoding="utf-8")
    assert len(AgentRegistry.from_file(wrapped)) == 1
    bare = tmp_path / "bare.json"
    bare.write_text(json.dumps([{"id": "b", "name": "B"}]), encoding="utf-8")
    assert AgentRegistry.from_file(bare).get("b").name == "B"


# ---------- Access tiers ----------


def test_access_tier_approval_model() -> None:
    assert not requires_approval(AccessTier.read_only)
    assert requires_approval(AccessTier.write_with_approval)
    assert requires_approval("privileged")
    assert requires_approval(AccessTier.destructive)
    assert AccessTier.read_only not in APPROVAL_REQUIRED_TIERS


# ---------- MCP bridge metadata ----------


def test_mcp_tool_maps_output_schema_and_risk_tier() -> None:
    registry = ToolRegistry()
    tool = register_mcp_tool(
        registry,
        {
            "name": "get_running_summary",
            "description": "read-only running summary",
            "inputSchema": {"type": "object"},
            "outputSchema": {"type": "object", "required": ["period", "source"]},
        },
        dispatch=lambda name, args: {},
        risk_tier="read_only",
    )
    assert tool.output_schema == {"type": "object", "required": ["period", "source"]}
    assert tool.metadata["risk_tier"] == "read_only"
    assert tool.input_schema == {"type": "object"}


def test_mcp_tool_without_optional_fields_still_registers() -> None:
    registry = ToolRegistry()
    tool = register_mcp_tool(
        registry, {"name": "t", "description": "d"}, dispatch=lambda name, args: {}
    )
    assert tool.output_schema is None
    assert "risk_tier" not in tool.metadata
    # defaults unchanged: least privilege + non-idempotent
    assert tool.idempotent is False
