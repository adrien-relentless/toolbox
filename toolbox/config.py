"""Lecture et validation de tools.json (la liste des outils du menu)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from toolbox import p2s
from toolbox.paths import DEFAULT_CONFIG_PATH, data_dir

CONFIG_PATH = data_dir() / "tools.json"


class ConfigError(Exception):
    """tools.json est absent, illisible ou mal formé."""


@dataclass(frozen=True)
class Tool:
    name: str
    path: Path | None = None
    args: list[str] = field(default_factory=list)
    cwd: Path | None = None
    p2s: str | None = None  # id PromptToShell

    @property
    def program(self) -> Path | None:
        """Programme à lancer : `path` s'il existe, sinon l'exe installé par PromptToShell."""
        if self.p2s and not (self.path and self.path.exists()):
            return p2s.installed_exe(self.p2s)
        return self.path

    @property
    def workdir(self) -> Path:
        """Dossier de travail : `cwd` s'il est donné, sinon le dossier du programme."""
        return self.cwd or self.program.parent


def ensure_config(path: Path = CONFIG_PATH, default: Path = DEFAULT_CONFIG_PATH) -> None:
    """Premier lancement : copie la liste publique, sans jamais écraser une liste existante."""
    if path.exists():
        return
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(default.read_bytes())
    except OSError as e:
        raise ConfigError(f"Impossible de créer {path} : {e.strerror or e}") from e


def load_tools(path: Path = CONFIG_PATH) -> list[Tool]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise ConfigError(f"Fichier introuvable : {path}") from e
    except json.JSONDecodeError as e:
        raise ConfigError(f"JSON invalide dans {path.name}, ligne {e.lineno} : {e.msg}") from e

    entries = data.get("tools") if isinstance(data, dict) else None
    if not isinstance(entries, list):
        raise ConfigError(f'{path.name} doit contenir une liste "tools".')

    tools = []
    for i, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict) or not entry.get("name"):
            raise ConfigError(f'Outil n°{i} : "name" est obligatoire.')
        if not entry.get("path") and not entry.get("p2s"):
            raise ConfigError(f'Outil « {entry["name"]} » : il faut "path" ou "p2s".')
        tool_id = entry.get("p2s")
        if tool_id is not None and not p2s.is_valid_id(tool_id):
            raise ConfigError(f'Outil « {entry["name"]} » : "p2s" invalide (minuscules, chiffres, tirets).')
        args = entry.get("args", [])
        if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
            raise ConfigError(f'Outil « {entry["name"]} » : "args" doit être une liste de textes.')
        cwd = entry.get("cwd")
        tools.append(Tool(
            name=str(entry["name"]),
            path=Path(entry["path"]) if entry.get("path") else None,
            args=args,
            cwd=Path(cwd) if cwd else None,
            p2s=tool_id,
        ))
    return tools
