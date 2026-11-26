"""Tâches du journal et leur cycle de vie (EtatTache)."""

from datetime import date
from enum import Enum

from bujo.exceptions import ErreurTransitionInterdite
from bujo.modeles.entree import Entree


class EtatTache(Enum):
    """États possibles d'une tâche."""

    A_FAIRE = "à faire"
    TERMINEE = "terminée"
    MIGREE = "migrée"
    PLANIFIEE = "planifiée"
    ABANDONNEE = "abandonnée"


# Symboles du rapid logging. Une tâche abandonnée garde sa puce : c'est son
# nom qui est barré (voir Tache.__str__).
SYMBOLES_TACHE: dict[EtatTache, str] = {
    EtatTache.A_FAIRE: "•",
    EtatTache.TERMINEE: "×",
    EtatTache.MIGREE: ">",
    EtatTache.PLANIFIEE: "<",
    EtatTache.ABANDONNEE: "•",
}

# Transitions autorisées depuis chaque état. Seul A_FAIRE en a : migrer ou
# planifier une tâche ne la déplace pas, on marque l'originale (> ou <) et
# on recrée la tâche dans le log cible. Les autres états sont donc finaux.
# Une table plutôt qu'une suite de if : migrer() et planifier() (semaine 2)
# s'appuieront sur la même règle.
TRANSITIONS_AUTORISEES: dict[EtatTache, frozenset[EtatTache]] = {
    EtatTache.A_FAIRE: frozenset({
        EtatTache.TERMINEE,
        EtatTache.ABANDONNEE,
        EtatTache.MIGREE,
        EtatTache.PLANIFIEE,
    }),
    EtatTache.TERMINEE: frozenset(),
    EtatTache.MIGREE: frozenset(),
    EtatTache.PLANIFIEE: frozenset(),
    EtatTache.ABANDONNEE: frozenset(),
}

# Caractère Unicode qui barre le caractère qui le précède.
_BARRE = "̶"


class Tache(Entree):
    """Tâche du journal : une chose à faire, avec un état."""

    def __init__(self, nom: str, description: str = "",
                 date_log: date | None = None) -> None:
        """Initialise une tâche, à l'état « à faire ».

        :param nom: nom court de la tâche, non vide.
        :param description: texte libre, facultatif.
        :param date_log: date du log de la tâche ; la date du jour par
            défaut.
        """
        super().__init__(nom, description, date_log)
        self._etat: EtatTache = EtatTache.A_FAIRE

    @property
    def etat(self) -> EtatTache:
        """État actuel de la tâche."""
        return self._etat

    def est_en_cours(self) -> bool:
        """Indique si la tâche est encore à faire."""
        return self._etat is EtatTache.A_FAIRE

    def terminer(self) -> None:
        """Marque la tâche comme terminée.

        :raises ErreurTransitionInterdite: si la tâche n'est plus à faire.
        """
        self._changer_etat(EtatTache.TERMINEE)

    def abandonner(self) -> None:
        """Abandonne la tâche, devenue sans objet.

        :raises ErreurTransitionInterdite: si la tâche n'est plus à faire.
        """
        self._changer_etat(EtatTache.ABANDONNEE)

    def _changer_etat(self, nouvel_etat: EtatTache) -> None:
        """Change d'état, si la transition est autorisée.

        :raises ErreurTransitionInterdite: si la transition est interdite.
        """
        if nouvel_etat not in TRANSITIONS_AUTORISEES[self._etat]:
            raise ErreurTransitionInterdite(
                f"Impossible de passer de « {self._etat.value} » "
                f"à « {nouvel_etat.value} » pour la tâche « {self.nom} »."
            )
        self._etat = nouvel_etat

    def symbole(self) -> str:
        """Renvoie le symbole du rapid logging selon l'état de la tâche."""
        return SYMBOLES_TACHE[self._etat]

    def __str__(self) -> str:
        """Renvoie la tâche telle qu'elle s'écrit, nom barré si abandonnée."""
        if self._etat is EtatTache.ABANDONNEE:
            nom_barre = "".join(c + _BARRE for c in self.nom)
            return f"{self.symbole()} {nom_barre}"
        return super().__str__()
