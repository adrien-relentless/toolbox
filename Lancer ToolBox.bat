@echo off
chcp 65001 >nul
title ToolBox
cd /d "%~dp0"

rem --- Trouver Python ---
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY where python >nul 2>nul && set "PY=python"
if not defined PY goto :nopython

rem --- Premiere fois : environnement + dependances ---
if exist ".venv\Scripts\pythonw.exe" goto :run
echo Premiere installation de ToolBox (1 minute)...
%PY% -m venv .venv || goto :err
".venv\Scripts\python.exe" -m pip install --upgrade pip -q
".venv\Scripts\python.exe" -m pip install -e . -q || goto :err

:run
start "" ".venv\Scripts\pythonw.exe" -m toolbox
exit /b 0

:nopython
echo Python n'est pas installe : https://www.python.org/downloads/
pause
exit /b 1

:err
echo L'installation a echoue. Supprime le dossier .venv puis relance ce fichier.
pause
exit /b 1
