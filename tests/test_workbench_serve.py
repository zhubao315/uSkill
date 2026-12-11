"""Serve-layer tests for `uskills workbench` (no network, no real uvicorn)."""

from __future__ import annotations

import stat
import sys
import types

import pytest

from workbench.server import serve


@pytest.fixture()
def fake_uvicorn(monkeypatch):
    """Replace uvicorn.run with a recorder so run() returns immediately."""
    calls: list[dict] = []
    module = types.ModuleType("uvicorn")

    def fake_run(app, **kwargs):  # noqa: ANN001, ARG001
        calls.append({"app": app, **kwargs})

    module.run = fake_run  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "uvicorn", module)
    return calls


def test_token_file_written_and_removed(tmp_path, fake_uvicorn, monkeypatch, capsys):
    token_path = tmp_path / "sub" / "token"
    monkeypatch.setattr(serve, "free_port", lambda start=8765: 8765)
    monkeypatch.setattr(serve.webbrowser, "open", lambda url: None)
    rc = serve.run(
        static=str(tmp_path / "missing-dist"),
        token_file=str(token_path),
        open_browser=False,
    )
    assert rc == 0
    # uvicorn ran, and the token file was cleaned up afterwards
    assert fake_uvicorn and fake_uvicorn[0]["port"] == 8765
    assert not token_path.exists()
    out = capsys.readouterr().out
    assert "token=" in out
    # guidance shown because dist is missing
    assert "npm ci" in out


def test_guidance_when_frontend_missing(tmp_path, fake_uvicorn, monkeypatch, capsys):
    monkeypatch.setattr(serve, "free_port", lambda start=8765: 8765)
    rc = serve.run(static=str(tmp_path / "nope"), open_browser=False)
    assert rc == 0
    out = capsys.readouterr().out
    assert "Frontend bundle not found" in out
    assert "npm run build" in out


def test_token_file_content_matches_url(tmp_path, fake_uvicorn, monkeypatch, capsys):
    """The 0600 token file must contain exactly the token in the printed URL."""
    token_path = tmp_path / "token"
    observed: dict[str, str] = {}

    def fake_run(app, **kwargs):  # noqa: ANN001
        # read the token while the server is supposedly running
        observed["file"] = token_path.read_text(encoding="utf-8")
        mode = token_path.stat().st_mode
        observed["mode"] = stat.S_IMODE(mode)

    module = sys.modules["uvicorn"]
    module.run = fake_run  # type: ignore[attr-defined]
    monkeypatch.setattr(serve, "free_port", lambda start=8765: 8765)
    monkeypatch.setattr(serve.webbrowser, "open", lambda url: None)
    rc = serve.run(
        static=str(tmp_path / "missing-dist"), token_file=str(token_path), open_browser=False
    )
    assert rc == 0
    out = capsys.readouterr().out
    url_token = out.split("token=", 1)[1].split()[0]
    assert observed["file"] == url_token
    assert observed["mode"] == 0o600
    assert not token_path.exists()


def test_free_port_skips_occupied():
    import socket

    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        s.listen(1)  # listening socket so connect_ex succeeds => port seen as busy
        busy = s.getsockname()[1]
        port = serve.free_port(busy)
        assert port != busy
        assert port >= busy


def test_issue_token_unique():
    from workbench.server.security import issue_token

    tokens = {issue_token() for _ in range(5)}
    assert len(tokens) == 5
    assert all(len(t) >= 32 for t in tokens)
