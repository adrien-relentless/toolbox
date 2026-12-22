"""Lancement d'un outil, détaché de ToolBox."""

from __future__ import annotations

import os
import subprocess

from toolbox import p2s
from toolbox.config import Tool

# Extensions que Windows ouvrirait dans un éditeur au lieu de les exécuter.
_POWERSHELL = {".ps1"}


class LaunchError(Exception):
    pass


def launch(tool: Tool) -> None:
    program = tool.program
    if program is None or not program.exists():
        if tool.p2s:
            _install_online(tool)
            return
        raise LaunchError(f"Introuvable : {program}")
    workdir = str(tool.workdir)

    if program.suffix.lower() in _POWERSHELL:
        subprocess.Popen(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
             "-File", str(program), *tool.args],
            cwd=workdir,
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
        return

    # os.startfile se comporte comme un double-clic : .exe, .bat, .vbs, .lnk, .py…
    try:
        os.startfile(str(program), arguments=subprocess.list2cmdline(tool.args), cwd=workdir)
    except OSError as e:
        raise LaunchError(f"{tool.name} : {e.strerror or e}") from e


def _install_online(tool: Tool) -> None:
    """Script PromptToShell dans une console visible : il installe l'outil puis le lance."""
    try:
        subprocess.Popen(
            p2s.install_command(tool.p2s),
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
    except OSError as e:
        raise LaunchError(f"{tool.name} : {e.strerror or e}") from e
