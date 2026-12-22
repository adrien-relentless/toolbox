"""Icône de la zone de notification et son menu."""

from __future__ import annotations

import ctypes
import logging
import os
import subprocess

import pystray
from pystray._win32 import Icon as _Win32Icon
from pystray._util import win32

from toolbox import autostart
from toolbox.config import CONFIG_PATH, ConfigError, Tool, ensure_config, load_tools
from toolbox.icon import make_icon
from toolbox.launcher import LaunchError, launch
from toolbox.paths import FROZEN, data_dir

log = logging.getLogger("toolbox")


class TrayIcon(_Win32Icon):
    """Le menu s'ouvre au clic gauche comme au clic droit."""

    def _on_notify(self, wparam, lparam):
        if lparam == win32.WM_LBUTTONUP:
            lparam = win32.WM_RBUTTONUP
        return super()._on_notify(wparam, lparam)


class ToolBox:
    def __init__(self) -> None:
        self.tools: list[Tool] = []
        self.error: str | None = None
        self.icon = TrayIcon("ToolBox", make_icon(), "ToolBox", menu=pystray.Menu(self._items))
        self.reload()

    # --- Menu -------------------------------------------------------------

    def _items(self):
        if self.error:
            yield pystray.MenuItem(f"⚠ {self.error}", None, enabled=False)
        elif not self.tools:
            yield pystray.MenuItem("Aucun outil dans tools.json", None, enabled=False)
        for tool in self.tools:
            yield pystray.MenuItem(tool.name, self._launcher(tool))
        yield pystray.Menu.SEPARATOR
        yield pystray.MenuItem("Modifier la liste des outils", self._open_config)
        yield pystray.MenuItem("Recharger la liste", lambda: self.reload(notify=True))
        yield pystray.MenuItem(
            "Lancer au démarrage de Windows",
            self._toggle_autostart,
            checked=lambda _: autostart.is_enabled(),
        )
        yield pystray.MenuItem("Quitter", lambda: self.icon.stop())

    def _launcher(self, tool: Tool):
        def run():
            try:
                launch(tool)
            except LaunchError as e:
                log.warning("%s", e)
                self.icon.notify(str(e), "ToolBox : lancement impossible")
        return run

    # --- Actions ----------------------------------------------------------

    def reload(self, notify: bool = False) -> None:
        try:
            ensure_config()
            self.tools = load_tools()
            self.error = None
        except ConfigError as e:
            self.tools, self.error = [], str(e)
            log.warning("%s", e)
        self.icon.update_menu()
        if notify:
            msg = self.error or f"{len(self.tools)} outil(s) chargé(s)."
            self.icon.notify(msg, "ToolBox")

    def _open_config(self) -> None:
        try:
            os.startfile(str(CONFIG_PATH), "edit")
        except OSError:  # aucun éditeur associé aux .json
            subprocess.Popen(["notepad.exe", str(CONFIG_PATH)])

    def _toggle_autostart(self) -> None:
        autostart.set_enabled(not autostart.is_enabled())
        self.icon.update_menu()

    def run(self) -> None:
        self.icon.run()


def main() -> None:
    if FROZEN:
        # PyInstaller modifie la recherche de DLL et les outils lancés en hériteraient.
        ctypes.windll.kernel32.SetDllDirectoryW(None)
    data_dir().mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        filename=data_dir() / "toolbox.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        encoding="utf-8",
    )
    ToolBox().run()
