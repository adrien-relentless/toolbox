import json
from pathlib import Path

import pytest

from toolbox.config import CONFIG_PATH, ConfigError, load_tools


def write(tmp_path: Path, data) -> Path:
    p = tmp_path / "tools.json"
    p.write_text(json.dumps(data) if not isinstance(data, str) else data, encoding="utf-8")
    return p


@pytest.mark.skipif(not CONFIG_PATH.exists(), reason="liste personnelle absente (dépôt public)")
def test_le_tools_json_du_projet_est_valide():
    assert load_tools(CONFIG_PATH)


def test_champs_par_defaut(tmp_path):
    (tool,) = load_tools(write(tmp_path, {"tools": [{"name": "A", "path": "C:\\x\\a.exe"}]}))
    assert tool.args == []
    assert tool.workdir == Path("C:\\x")


def test_cwd_explicite(tmp_path):
    (tool,) = load_tools(write(tmp_path, {"tools": [{"name": "A", "path": "C:\\x\\a.exe", "cwd": "D:\\w"}]}))
    assert tool.workdir == Path("D:\\w")


@pytest.mark.parametrize("data", [
    "{ pas du json",
    {"outils": []},
    {"tools": [{"name": "A"}]},
    {"tools": [{"name": "A", "path": "a.exe", "args": "--x"}]},
])
def test_config_invalide(tmp_path, data):
    with pytest.raises(ConfigError):
        load_tools(write(tmp_path, data))


def test_fichier_absent(tmp_path):
    with pytest.raises(ConfigError):
        load_tools(tmp_path / "absent.json")
