"""Tests never reach a real model: fake `codex` and `claude` come first on PATH (12-13: an unstubbed helper made each
pytest run spend real Codex calls)."""
import os

import pytest


@pytest.fixture(autouse=True)
def no_real_models(tmp_path_factory, monkeypatch):
    b = tmp_path_factory.mktemp("fakebin")
    for name in ("codex", "claude"):
        f = b / name
        f.write_text("#!/bin/sh\necho \"real $0 called in a test\" >&2\nexit 1\n")
        f.chmod(0o755)
    monkeypatch.setenv("PATH", f"{b}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("CLAUDE", str(b / "claude"))
