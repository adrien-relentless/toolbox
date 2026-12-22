"""Emplacements des fichiers, depuis les sources ou dans la version compilée."""

from __future__ import annotations

import os
import sys
from pathlib import Path

FROZEN = bool(getattr(sys, "frozen", False))
PROJECT_DIR = Path(__file__).resolve().parent.parent


def data_dir(frozen: bool = FROZEN) -> Path:
    """Dossier de tools.json et toolbox.log.

    Version compilée : %APPDATA%, car chaque mise à jour efface le dossier du programme.
    """
    if not frozen:
        return PROJECT_DIR
    base = os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming"
    return Path(base) / "ToolBox"


# PyInstaller place les données à côté du paquet : même chemin relatif dans les deux cas.
DEFAULT_CONFIG_PATH = PROJECT_DIR / "tools.public.json"
