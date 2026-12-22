from pathlib import Path

import pytest

from toolbox.config import Tool
from toolbox.launcher import LaunchError, launch


def test_outil_introuvable(tmp_path):
    with pytest.raises(LaunchError):
        launch(Tool(name="X", path=tmp_path / "absent.exe"))


def test_appel_startfile(tmp_path, monkeypatch):
    exe = tmp_path / "outil.exe"
    exe.touch()
    calls = []
    monkeypatch.setattr("os.startfile", lambda *a, **kw: calls.append((a, kw)))
    launch(Tool(name="X", path=exe, args=["--a b"]))
    (args, kw), = calls
    assert args == (str(exe),)
    assert kw == {"arguments": '"--a b"', "cwd": str(tmp_path)}
