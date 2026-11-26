"""Notes du journal : informations à retenir."""

from bujo.modeles.entree import Entree


class Note(Entree):
    """Note du journal : une information à retenir, sans action à mener.

    Une note n'a pas d'état : elle ne peut être ni terminée, ni migrée.
    """

    def symbole(self) -> str:
        """Renvoie le symbole d'une note : un tiret."""
        return "–"
