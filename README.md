# ToolBox

> **Logiciel généré par IA.** Le code est écrit par une IA (Claude, d'Anthropic, via Claude Code)
> à partir des demandes de l'auteur.

Une icône dans la zone de notification de Windows. Un clic ouvre un menu avec la liste de
vos outils ; un clic sur un outil le lance.

## Utilisation

1. Double-clic sur **`Lancer ToolBox.bat`** (la première fois, il installe ce qu'il faut).
   Ensuite, `ToolBox.vbs` suffit.
2. Clic sur l'icône (caisse bleue) près de l'horloge → choisir un outil.

Le menu propose aussi :

- **Modifier la liste des outils** : ouvre `tools.json`.
- **Recharger la liste** : prend en compte les changements sans relancer ToolBox.
- **Lancer au démarrage de Windows** : à cocher si on veut (désactivé par défaut).
- **Quitter**.

Astuce : pour que l'icône reste toujours visible, Paramètres Windows › Personnalisation ›
Barre des tâches › Autres icônes de la barre d'état › activer « ToolBox ».

## Ajouter un outil

Dans `tools.json` (menu › Modifier la liste des outils) :

```json
{ "name": "Mon outil", "path": "D:\\Outils\\MonOutil\\MonOutil.exe" }
```

Champs optionnels : `"args": ["--option"]`, `"cwd": "D:\\dossier"` (par défaut, le dossier du
programme). Tout ce qui s'ouvre par un double-clic marche (`.exe`, `.bat`, `.vbs`, `.lnk`…) ;
les `.ps1` sont lancés avec PowerShell.

### Outils PromptToShell

```json
{ "name": "iCable", "p2s": "icable" }
```

Si l'outil est déjà installé, ToolBox le lance. Sinon, une console s'ouvre, télécharge l'outil
depuis PromptToShell, l'installe et le lance. Si `"path"` est aussi donné et existe, il passe
en premier.

## Version compilée

`ToolBox.exe` fonctionne sans Python. Au premier lancement, il crée la liste des outils dans
`%APPDATA%\ToolBox\tools.json` ; les mises à jour ne la modifient pas.

Pour le compiler dans `dist\ToolBox\` :

```bash
.venv/Scripts/python.exe -m pip install -e ".[dev,build]"
.venv/Scripts/python.exe -m PyInstaller --noconfirm ToolBox.spec
```

## Licence

[MIT](LICENSE).
