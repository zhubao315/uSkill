"""Minimal stdio JSON-RPC MCP client (no external SDK dependency).

Implements the slice of MCP that the Gateway needs for real server sessions:
``initialize`` → ``tools/list`` → ``tools/call`` (+ optional ``resources/read``),
with per-request timeouts, one automatic reconnect, and execution evidence.

This is a *client*: it connects out to MCP servers that the operator
configured. It is not an MCP server and must not be presented as one.

Protocol notes: newline-delimited JSON-RPC 2.0 over the server's stdio,
``MCP-Protocol-Version: 2025-03-26`` negotiated at initialize.
"""

from __future__ import annotations

import json
import subprocess
import threading
import time
from dataclasses import dataclass, field
from typing import Any


class MCPError(RuntimeError):
    def __init__(self, message: str, *, code: int | None = None, data: Any = None) -> None:
        super().__init__(message)
        self.code = code
        self.data = data


@dataclass
class MCPSessionEvidence:
    """What actually happened on the wire — recorded for audits, never faked."""

    server: str
    initialized: bool = False
    protocol_version: str = ""
    tools: list[str] = field(default_factory=list)
    calls: list[dict[str, Any]] = field(default_factory=list)
    reconnects: int = 0
    started_at: str = ""
    ended_at: str = ""


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


class MCPClient:
    """One client session against one configured MCP server command."""

    PROTOCOL_VERSION = "2025-03-26"

    def __init__(
        self,
        server_name: str,
        command: list[str],
        *,
        env: dict[str, str] | None = None,
        timeout_s: float = 30.0,
        authorized_tools: set[str] | None = None,
    ) -> None:
        self.server_name = server_name
        self._command = command
        self._env = env
        self._timeout = timeout_s
        # Per-tool authorization: None = allow all (operator's choice),
        # set = only these tool names may be called.
        self._authorized = authorized_tools
        self._proc: subprocess.Popen[str] | None = None
        self._lock = threading.Lock()
        self._next_id = 1
        self.evidence = MCPSessionEvidence(server=server_name, started_at=_now())

    # -- lifecycle ---------------------------------------------------------

    def _spawn(self) -> None:
        self._proc = subprocess.Popen(
            self._command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            env=self._env,
        )

    def close(self) -> None:
        if self._proc and self._proc.poll() is None:
            try:
                self._proc.stdin.close()  # type: ignore[union-attr]
                self._proc.wait(timeout=5)
            except (OSError, subprocess.SubprocessError):
                self._proc.kill()
        self._proc = None
        self.evidence.ended_at = _now()

    def __enter__(self) -> MCPClient:
        self.connect()
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()

    # -- transport ---------------------------------------------------------

    def _send(self, payload: dict[str, Any]) -> None:
        if self._proc is None:
            self._spawn()
        elif self._proc.poll() is not None:
            # A dead peer must NOT be silently respawned here: an MCP session
            # requires a fresh initialize handshake, which only the reconnect
            # path performs (and counts).
            raise MCPError(f"server {self.server_name} connection lost")
        assert self._proc and self._proc.stdin
        self._proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self._proc.stdin.flush()

    def _recv(self, want_id: int) -> dict[str, Any]:
        import select

        assert self._proc and self._proc.stdout
        deadline = time.monotonic() + self._timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise MCPError(f"timeout after {self._timeout}s waiting for response", code=-32000)
            # select() enforces the deadline even when the pipe delivers
            # nothing (a blocking readline would ignore our timeout).
            ready, _, _ = select.select([self._proc.stdout], [], [], remaining)
            if not ready:
                raise MCPError(f"timeout after {self._timeout}s waiting for response", code=-32000)
            line = self._proc.stdout.readline()
            if not line:
                raise MCPError(f"server {self.server_name} closed the connection")
            line = line.strip()
            if not line:
                continue
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue  # stderr-ish noise on stdout: skip
            if msg.get("id") == want_id:
                return msg
            # notifications for other ids: ignored in v1

    def _request(self, method: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        with self._lock:
            req_id = self._next_id
            self._next_id += 1
            self._send(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "method": method,
                    "params": params or {},
                }
            )
            msg = self._recv(req_id)
            if "error" in msg:
                err = msg["error"]
                raise MCPError(
                    str(err.get("message", "rpc error")),
                    code=err.get("code"),
                    data=err.get("data"),
                )
            return msg.get("result", {})

    def _request_with_reconnect(
        self, method: str, params: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        try:
            return self._request(method, params)
        except (MCPError, OSError):
            # one automatic reconnect, then re-handshake and retry once
            self.evidence.reconnects += 1
            self._proc = None
            self.connect()
            return self._request(method, params)

    # -- MCP operations ----------------------------------------------------

    def connect(self) -> dict[str, Any]:
        result = self._request(
            "initialize",
            {
                "protocolVersion": self.PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "uskill-gateway", "version": "1"},
            },
        )
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        self.evidence.initialized = True
        self.evidence.protocol_version = str(result.get("protocolVersion", ""))
        return result

    def list_tools(self) -> list[dict[str, Any]]:
        result = self._request_with_reconnect("tools/list")
        tools = result.get("tools", [])
        self.evidence.tools = [t.get("name", "") for t in tools]
        return tools

    def call_tool(self, name: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
        if self._authorized is not None and name not in self._authorized:
            raise MCPError(f"tool {name!r} is not in the authorized set", code=-32601)
        started = _now()
        result = self._request_with_reconnect(
            "tools/call", {"name": name, "arguments": arguments or {}}
        )
        self.evidence.calls.append(
            {
                "tool": name,
                "arguments_hash": _digest(arguments or {}),
                "at": started,
                "ended_at": _now(),
                "is_error": bool(result.get("isError")),
            }
        )
        return result

    def read_resource(self, uri: str) -> dict[str, Any]:
        return self._request_with_reconnect("resources/read", {"uri": uri})


def _digest(value: Any) -> str:
    import hashlib

    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()[:16]
