"""Fake MCP server for client session tests: speaks newline-delimited
JSON-RPC 2.0 over stdio. It is a real protocol peer, not a mock of results.
"""

from __future__ import annotations

import json
import sys

TOOLS = [
    {"name": "echo", "description": "echo back", "inputSchema": {"type": "object"}},
    {
        "name": "secret_tool",
        "description": "not authorized in tests",
        "inputSchema": {"type": "object"},
    },
]


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = msg.get("method", "")
        msg_id = msg.get("id")
        if msg_id is None:  # notification
            continue
        if method == "initialize":
            result = {
                "protocolVersion": "2025-03-26",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "fake-mcp", "version": "0"},
            }
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            name = msg.get("params", {}).get("name")
            if name == "secret_tool":
                result = {
                    "isError": True,
                    "content": [{"type": "text", "text": "denied"}],
                }
            else:
                args = msg.get("params", {}).get("arguments", {})
                result = {"content": [{"type": "text", "text": json.dumps(args, sort_keys=True)}]}
        else:
            result = {"error": {"code": -32601, "message": f"unknown method {method}"}}
            sys.stdout.write(
                json.dumps({"jsonrpc": "2.0", "id": msg_id, "error": result["error"]}) + "\n"
            )
            sys.stdout.flush()
            continue
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg_id, "result": result}) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
