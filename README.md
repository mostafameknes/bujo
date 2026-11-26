# bujo — bibliothèque Python de Bullet Journal

![CI](https://github.com/mostafameknes/bujo/actions/workflows/ci.yml/badge.svg)

Bibliothèque Python pour gérer les entrées d'un Bullet Journal (tâches,
événements, notes), leur cycle de vie et leur organisation en logs.

## Installation

Le projet utilise Python 3.12 et un environnement conda.

```bash
git clone https://github.com/mostafameknes/bujo.git
cd bujo
conda create -n bujo python=3.12
conda activate bujo
pip install -r requirements.txt
```

## Utilisation

```python
from datetime import date, time

from bujo import Evenement, Note, Tache

courses = Tache("Faire les courses", "lait, pain")
courses.terminer()
print(courses)          # × Faire les courses

reunion = Evenement("Point projet", date(2026, 12, 3), time(14, 0))
print(reunion)          # ○ Point projet (03/12/2026 à 14:00)

print(Note("Code wifi : 1234"))   # – Code wifi : 1234
```

Une transition interdite lève une exception :

```python
from bujo import ErreurTransitionInterdite, Tache

tache = Tache("Réserver le train")
tache.abandonner()
try:
    tache.terminer()
except ErreurTransitionInterdite as erreur:
    print(erreur)
```

Le vocabulaire, les symboles et les règles de transition sont décrits dans
[docs/conception.md](docs/conception.md).

## Vérifier le code

```bash
flake8 bujo tests     # PEP 8 et présence des docstrings
pytest                # tests unitaires
pytest --cov=bujo     # tests et couverture
```

La même vérification est lancée par GitHub Actions à chaque push et à
chaque Pull Request (`.github/workflows/ci.yml`).

## Organisation du dépôt

```text
bujo/
├── exceptions.py       # ErreurBujo et ses sous-classes
└── modeles/
    ├── entree.py       # classe abstraite Entree
    ├── tache.py        # Tache, EtatTache, table des transitions
    ├── evenement.py    # Evenement
    └── note.py         # Note
tests/                  # tests pytest
docs/conception.md      # glossaire, symboles, transitions
```
