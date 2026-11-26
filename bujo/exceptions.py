"""Exceptions personnalisées de la bibliothèque bujo.

Toutes héritent de ErreurBujo : un programme qui utilise la bibliothèque
peut ainsi intercepter toutes ses erreurs avec un seul ``except``.
"""


class ErreurBujo(Exception):
    """Classe de base de toutes les exceptions de la bibliothèque."""


class ErreurNomVide(ErreurBujo):
    """Le nom d'une entrée est vide ou ne contient que des espaces."""


class ErreurDateInvalide(ErreurBujo):
    """Une date ou une heure n'a pas le type attendu."""


class ErreurTransitionInterdite(ErreurBujo):
    """Le changement d'état demandé est interdit pour cette tâche."""


class ErreurEntreeIntrouvable(ErreurBujo):
    """Aucune entrée ne correspond à l'identifiant demandé."""
