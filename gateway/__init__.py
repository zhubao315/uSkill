"""ZHUBAO Agent Gateway — protected remote entry over the uSkill runtime.

v1 scope (Round 2 PROMPT 02): read-only discovery + task routing + run/audit
readback. No skill execution, no writes to Agent directories. See
docs/gateway/AGENT_GATEWAY_DESIGN.md for the full architecture and roadmap.
"""

from .app import create_gateway_app

__all__ = ["create_gateway_app"]
