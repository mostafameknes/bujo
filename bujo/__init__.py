"""Bibliothèque Python de Bullet Journal.

Exemple ::

    from bujo import Tache

    tache = Tache("Faire les courses")
    tache.terminer()
    print(tache)   # × Faire les courses
"""

from bujo.exceptions import (
    ErreurBujo,
    ErreurDateInvalide,
    ErreurEntreeIntrouvable,
    ErreurNomVide,
    ErreurTransitionInterdite,
)
from bujo.modeles import Entree, EtatTache, Evenement, Note, Tache

__version__ = "0.1.0"

__all__ = [
    "Entree",
    "ErreurBujo",
    "ErreurDateInvalide",
    "ErreurEntreeIntrouvable",
    "ErreurNomVide",
    "ErreurTransitionInterdite",
    "EtatTache",
    "Evenement",
    "Note",
    "Tache",
]
