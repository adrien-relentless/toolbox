import json
from pathlib import Path

import pytest

from toolbox import autostart
from toolbox.config import ConfigError, ensure_config, load_tools
from toolbox.paths import DEFAULT_CONFIG_PATH, PROJECT_DIR, data_dir


def test_la_liste_publique_n_a_aucun_chemin_personnel():
    tools = load_tools(DEFAULT_CONFIG_PATH)
    assert tools
    assert all(t.p2s and t.path is None and t.cwd is None for t in tools)


def test_premier_lancement_copie_la_liste(tmp_path):
    f = tmp_path / "ToolBox" / "tools.json"
    ensure_config(f)
    assert load_tools(f) == load_tools(DEFAULT_CONFIG_PATH)


def test_une_liste_existante_est_conservee(tmp_path):
    f = tmp_path / "tools.json"
    f.write_text(json.dumps({"tools": []}), encoding="utf-8")
    ensure_config(f)
    assert load_tools(f) == []


def test_liste_publique_manquante(tmp_path):
    with pytest.raises(ConfigError):
        ensure_config(tmp_path / "tools.json", default=tmp_path / "absent.json")


def test_dossier_des_donnees(monkeypatch):
    monkeypatch.setenv("APPDATA", "C:\\Users\\x\\Roaming")
    assert data_dir(frozen=False) == PROJECT_DIR
    assert data_dir(frozen=True) == Path("C:\\Users\\x\\Roaming\\ToolBox")


def test_commande_de_demarrage_compilee(monkeypatch):
    monkeypatch.setattr("sys.executable", "C:\\P 2\\ToolBox.exe")
    assert autostart.command(frozen=True) == "\"C:\\P 2\\ToolBox.exe\""
    assert "ToolBox.vbs" in autostart.command(frozen=False)
