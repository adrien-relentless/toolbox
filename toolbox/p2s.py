"""Outils PromptToShell : emplacement une fois installés et commande d'installation en ligne."""

from __future__ import annotations

import os
import re
from pathlib import Path

# Seul endroit à modifier si le domaine change. Ne mettre qu'un domaine déjà acheté.
BASE_URL = "https://prompttoshell.netlify.app"

# L'id finit dans une commande PowerShell : rien d'autre que ces caractères.
_ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def is_valid_id(value: object) -> bool:
    return isinstance(value, str) and _ID.fullmatch(value) is not None


def installed_exe(tool_id: str) -> Path:
    """Exe posé par le script en ligne (Windows ignore la casse : icable = iCable)."""
    base = os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
    return Path(base) / "PromptToShell" / tool_id / f"{tool_id}.exe"


def install_command(tool_id: str) -> list[str]:
    """Installe puis lance l'outil. En cas d'erreur, la console reste ouverte."""
    script = (
        f"try {{ irm {BASE_URL}/{tool_id} | iex }} "
        "catch { Write-Host $_ -ForegroundColor Red; Read-Host 'Entrée pour fermer' }"
    )
    return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script]
