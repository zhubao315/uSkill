"""Unified error envelope for the Gateway.

Every error response has the same shape so clients can branch on `code`
without parsing messages:

    {"error": {"code": "...", "message": "...", "request_id": "..."}}
"""

from __future__ import annotations

from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.responses import Response


class GatewayError(Exception):
    """Domain error carrying an HTTP status and a stable machine code."""

    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message


def error_response(
    status: int,
    code: str,
    message: str,
    *,
    request_id: str = "",
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    body: dict[str, Any] = {"error": {"code": code, "message": message, "request_id": request_id}}
    return JSONResponse(status_code=status, content=body, headers=headers)


async def gateway_error_handler(request: Request, exc: Exception) -> Response:
    if isinstance(exc, GatewayError):
        return error_response(
            exc.status,
            exc.code,
            exc.message,
            request_id=getattr(request.state, "request_id", ""),
        )
    # Never leak internals: unexpected errors collapse to a generic 500.
    return error_response(
        500,
        "internal_error",
        "internal error",
        request_id=getattr(request.state, "request_id", ""),
    )
