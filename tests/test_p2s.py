import json
from pathlib import Path

import pytest

from toolbox import p2s
from toolbox.config import ConfigError, Tool, load_tools
from toolbox.launcher import launch


@pytest.fixture
def calls(tmp_path, monkeypatch):
    """Aucun vrai lancement : on note seulement ce qui serait exécuté."""
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "local"))
    seen = []
    monkeypatch.setattr("os.startfile", lambda path, **kw: seen.append(("exe", path)))
    monkeypatch.setattr("subprocess.Popen", lambda cmd, **kw: seen.append(("console", cmd[-1])))
    return seen


def make_exe(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch()
    return path


def test_absent_lance_la_commande_en_ligne(calls):
    launch(Tool(name="iCable", p2s="icable"))
    ((kind, script),) = calls
    assert kind == "console"
    assert f"irm {p2s.BASE_URL}/icable | iex" in script


def test_installe_lance_l_exe(calls):
    exe = make_exe(p2s.installed_exe("icable"))
    launch(Tool(name="iCable", p2s="icable"))
    assert calls == [("exe", str(exe))]


def test_le_chemin_local_est_prioritaire(calls, tmp_path):
    make_exe(p2s.installed_exe("icable"))
    local = make_exe(tmp_path / "dev" / "iCable.exe")
    launch(Tool(name="iCable", path=local, p2s="icable"))
    assert calls == [("exe", str(local))]


def test_config_p2s_sans_path(tmp_path):
    f = tmp_path / "tools.json"
    f.write_text(json.dumps({"tools": [{"name": "iCable", "p2s": "icable"}]}), encoding="utf-8")
    (tool,) = load_tools(f)
    assert tool.path is None and tool.p2s == "icable"


@pytest.mark.parametrize("bad", ["x; calc", "../x", "A", "", "x\n", 3])
def test_id_invalide_refuse(tmp_path, bad):
    f = tmp_path / "tools.json"
    f.write_text(json.dumps({"tools": [{"name": "X", "path": "a.exe", "p2s": bad}]}), encoding="utf-8")
    with pytest.raises(ConfigError):
        load_tools(f)
