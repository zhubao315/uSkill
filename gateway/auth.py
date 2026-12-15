"""Authentication, principals and rate limiting for the Agent Gateway.

Execution modes (see docs/gateway/AUTHORIZATION_MODEL.md):

- ``LOCAL``               loopback-only, no token required (dev/test parity
                          with the Workbench guard).
- ``PRIVATE_NETWORK``     loopback + RFC1918 peers, token required.
- ``REMOTE_AUTHENTICATED`` any peer, token required; TLS terminated by the
                          reverse proxy, never by this process.

Tokens are operator-issued bearer tokens mapped to principals. v1 keeps the
mapping in configuration (env or file); OAuth/OIDC is the documented next
step and must not be faked before it exists.
"""

from __future__ import annotations

import ipaddress
import os
import time
from dataclasses import dataclass, field
from typing import Any

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

from .errors import error_response

TOKEN_ENV = "USKILL_GATEWAY_TOKENS"  # JSON: {"<token>": "<principal>"} or comma list
MODE_ENV = "USKILL_GATEWAY_MODE"  # LOCAL | PRIVATE_NETWORK | REMOTE_AUTHENTICATED
VALID_MODES = {"LOCAL", "PRIVATE_NETWORK", "REMOTE_AUTHENTICATED"}

PRIVATE_NETS = [
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
]


def _is_private(ip: str) -> bool:
    try:
        addr = ipaddress.ip_address(ip)
    except ValueError:
        return False
    return any(addr in net for net in PRIVATE_NETS)


@dataclass
class Principal:
    principal_id: str
    scopes: list[str] = field(default_factory=lambda: ["read"])


def load_tokens(raw: str | None = None) -> dict[str, Principal]:
    """Parse the token configuration. Returns {} when unset (LOCAL mode only)."""
    raw = raw if raw is not None else os.environ.get(TOKEN_ENV, "")
    raw = raw.strip()
    if not raw:
        return {}
    if raw.startswith("{"):
        import json

        data: dict[str, Any] = json.loads(raw)
        return {token: Principal(principal_id=str(pid)) for token, pid in data.items()}
    # comma-separated list → anonymous-ish principals token-1, token-2, ...
    return {
        t.strip(): Principal(principal_id=f"token-{i + 1}")
        for i, t in enumerate(raw.split(","))
        if t.strip()
    }


class _SlidingWindow:
    """Per-principal fixed-window counter (simple, dependency-free)."""

    def __init__(self, limit: int, window_s: float) -> None:
        self._limit = limit
        self._window = window_s
        self._hits: dict[str, list[float]] = {}

    def allow(self, key: str) -> bool:
        now = time.monotonic()
        hits = [t for t in self._hits.get(key, []) if now - t < self._window]
        if len(hits) >= self._limit:
            self._hits[key] = hits
            return False
        hits.append(now)
        self._hits[key] = hits
        return True


class GatewayAuth(BaseHTTPMiddleware):
    """Enforce mode, bearer auth, and rate limits; stamp principal + request id."""

    def __init__(
        self,
        app: ASGIApp,
        *,
        mode: str = "LOCAL",
        tokens: dict[str, Principal] | None = None,
        rate_limit: int = 120,
        rate_window_s: float = 60.0,
    ) -> None:
        super().__init__(app)
        if mode not in VALID_MODES:
            raise ValueError(f"invalid gateway mode {mode!r}")
        self._mode = mode
        self._tokens = tokens if tokens is not None else load_tokens()
        if mode != "LOCAL" and not self._tokens:
            raise ValueError(f"mode {mode} requires at least one token ({TOKEN_ENV})")
        self._limiter = _SlidingWindow(rate_limit, rate_window_s)

    # Paths exempt from bearer auth (liveness probes; no data, no state).
    PUBLIC_PATHS = {"/healthz"}

    async def dispatch(self, request, call_next):
        import secrets

        request_id = secrets.token_hex(8)
        request.state.request_id = request_id
        request.state.principal = None

        client_ip = request.client.host if request.client else ""
        if self._mode == "LOCAL" and client_ip and not _is_private(client_ip):
            return error_response(
                403,
                "local_mode_only",
                "gateway is in LOCAL mode",
                request_id=request_id,
            )
        if self._mode == "PRIVATE_NETWORK" and client_ip and not _is_private(client_ip):
            return error_response(
                403,
                "private_network_only",
                "peer is outside private networks",
                request_id=request_id,
            )

        # Liveness probe is public by design (docs/gateway/API_CONTRACT.md);
        # it exposes only version/mode/counters, never skill or task data.
        if self._mode != "LOCAL" and request.url.path not in self.PUBLIC_PATHS:
            header = request.headers.get("authorization", "")
            token = header[7:].strip() if header.lower().startswith("bearer ") else ""
            principal = self._tokens.get(token) if token else None
            if principal is None:
                return error_response(
                    401,
                    "unauthorized",
                    "valid bearer token required",
                    request_id=request_id,
                )
            request.state.principal = principal
            if not self._limiter.allow(principal.principal_id):
                return error_response(
                    429,
                    "rate_limited",
                    "rate limit exceeded",
                    request_id=request_id,
                    headers={"Retry-After": "60"},
                )
        response = await call_next(request)
        response.headers["X-Request-Id"] = request_id
        return response
