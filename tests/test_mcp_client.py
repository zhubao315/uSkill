"""MCP client session tests against a real stdio JSON-RPC peer server.

The server (tests/fixtures/fake_mcp_server.py) is a genuine protocol
implementation — these tests exercise the client's wire behaviour (handshake,
listing, calling, authorization gate, timeouts, evidence), never faked
results.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pytest

from gateway.mcp_client import MCPClient, MCPError

FIXTURE = str(Path(__file__).parent / "fixtures" / "fake_mcp_server.py")


def _client(**kw) -> MCPClient:
    return MCPClient("fake", [sys.executable, FIXTURE], timeout_s=kw.pop("timeout_s", 10.0), **kw)


def test_initialize_handshake_and_protocol_version():
    with _client() as c:
        assert c.evidence.initialized is True
        assert c.evidence.protocol_version == "2025-03-26"


def test_tools_list():
    with _client() as c:
        tools = c.list_tools()
    assert {t["name"] for t in tools} == {"echo", "secret_tool"}
    assert c.evidence.tools == ["echo", "secret_tool"]


def test_tools_call_roundtrip_and_evidence():
    with _client() as c:
        result = c.call_tool("echo", {"hello": "world"})
    text = result["content"][0]["text"]
    assert json.loads(text) == {"hello": "world"}
    assert len(c.evidence.calls) == 1
    call = c.evidence.calls[0]
    assert call["tool"] == "echo"
    assert call["is_error"] is False
    assert len(call["arguments_hash"]) == 16


def test_authorized_tool_set_blocks_unauthorized_call():
    with _client(authorized_tools={"echo"}) as c:
        c.list_tools()
        with pytest.raises(MCPError):
            c.call_tool("secret_tool", {})
        ok = c.call_tool("echo", {"a": 1})
    assert ok["content"]


def test_server_error_propagates_as_rpc_error():
    with _client() as c, pytest.raises(MCPError) as ei:
        c._request("nonexistent/method")
    assert ei.value.code == -32601


def test_timeout_when_server_silent():
    # A server that never answers must hit the client timeout, not hang forever.
    c = MCPClient("silent", [sys.executable, "-c", "import time; time.sleep(30)"], timeout_s=1.0)
    t0 = time.monotonic()
    with pytest.raises(MCPError, match="timeout"):
        c.connect()
    assert time.monotonic() - t0 < 10
    c.close()


def test_reconnect_after_server_death():
    c = _client()
    c.connect()
    c.list_tools()
    # kill the server process; next request must reconnect + re-handshake once
    assert c._proc is not None
    c._proc.kill()
    c._proc.wait(timeout=5)
    tools = c.list_tools()  # exercises _request_with_reconnect
    assert {t["name"] for t in tools} == {"echo", "secret_tool"}
    assert c.evidence.reconnects >= 1
    c.close()
