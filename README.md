# bujo — bibliothèque Python de Bullet Journal

Bibliothèque Python pour gérer les entrées d'un Bullet Journal (tâches,
événements, notes), leur cycle de vie et leur organisation en logs.

## Installation

Le projet utilise Python 3.12 et un environnement conda.

```bash
git clone https://github.com/UTILISATEUR/bujo.git
cd bujo
conda create -n bujo python=3.12
conda activate bujo
pip install -r requirements.txt
```

## Vérifier le code

```bash
flake8 bujo tests     # PEP 8 et présence des docstrings
pytest                # tests unitaires
```
