# -*- mode: python ; coding: utf-8 -*-
# Compile dist/ToolBox/ToolBox.exe. En dossier et non en fichier unique : démarrage plus
# rapide, et rien ne reste dans %TEMP% quand le script de mise à jour ferme ToolBox.
import sys
from pathlib import Path

sys.path.insert(0, SPECPATH)
from toolbox.icon import make_icon

icon = Path(SPECPATH) / "build" / "toolbox.ico"
icon.parent.mkdir(exist_ok=True)
make_icon(256).save(icon, sizes=[(n, n) for n in (16, 24, 32, 48, 64, 128, 256)])

a = Analysis(["toolbox/__main__.py"], pathex=[SPECPATH], datas=[("tools.public.json", ".")])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="ToolBox", icon=str(icon),
          console=False, upx=False)
coll = COLLECT(exe, a.binaries, a.datas, name="ToolBox", upx=False)
