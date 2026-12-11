"""Run the local Workbench service: `uskills workbench`."""

from __future__ import annotations

import contextlib
import os
import socket
import webbrowser
from pathlib import Path

from .app import create_app
from .security import issue_token


def free_port(start: int = 8765) -> int:
    for port in range(start, start + 20):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    raise RuntimeError("no free loopback port found")


def build_guidance() -> str:
    """Instructions shown when the frontend bundle has not been built yet."""
    return (
        "Frontend bundle not found (workbench/web/dist).\n"
        "The API will run without UI. To build the Workbench UI:\n"
        "  cd workbench/web && npm ci && npm run build\n"
        "Then re-run `uskills workbench`."
    )


def run(
    *,
    skills: str = "skills",
    runs_dir: str = ".uskills/runs",
    static: str | None = None,
    open_browser: bool = True,
    token_file: str | None = None,
) -> int:
    import uvicorn

    token = issue_token()
    os.environ["USKILL_WORKBENCH_TOKEN"] = token
    port = free_port()
    web_dir = Path(static) if static else Path(__file__).resolve().parents[1] / "web" / "dist"
    has_ui = web_dir.is_dir()
    app = create_app(
        skills_root=skills,
        runs_dir=runs_dir,
        static_dir=web_dir if has_ui else None,
        token=token,
    )
    url = f"http://127.0.0.1:{port}/?token={token}"
    written_token_file: Path | None = None
    try:
        if token_file:
            # 0600 pairing-token handoff for local tooling; removed on exit.
            written_token_file = Path(token_file)
            written_token_file.parent.mkdir(parents=True, exist_ok=True)
            written_token_file.write_text(token, encoding="utf-8")
            os.chmod(written_token_file, 0o600)
        if not has_ui:
            print(build_guidance())
        print(f"uSkill Workbench  ->  {url}")
        print("Loopback only. Press Ctrl+C to stop.")
        if open_browser and has_ui:
            with contextlib.suppress(Exception):
                webbrowser.open(url)
        uvicorn.run(app, host="127.0.0.1", port=port, log_level="info")
    finally:
        if written_token_file is not None:
            with contextlib.suppress(OSError):
                written_token_file.unlink()
    return 0
