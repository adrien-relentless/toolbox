"""Option « Lancer au démarrage de Windows » (clé Run de l'utilisateur, désactivée par défaut)."""

from __future__ import annotations

import sys
import winreg

from toolbox.paths import FROZEN, PROJECT_DIR

RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
VALUE_NAME = "ToolBox"


def command(frozen: bool = FROZEN) -> str:
    if frozen:
        return f'"{sys.executable}"'
    return f'wscript.exe "{PROJECT_DIR / "ToolBox.vbs"}"'


def is_enabled() -> bool:
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
            value, _ = winreg.QueryValueEx(key, VALUE_NAME)
    except FileNotFoundError:
        return False
    return value == command()


def set_enabled(enabled: bool) -> None:
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
        if enabled:
            winreg.SetValueEx(key, VALUE_NAME, 0, winreg.REG_SZ, command())
        else:
            try:
                winreg.DeleteValue(key, VALUE_NAME)
            except FileNotFoundError:
                pass
