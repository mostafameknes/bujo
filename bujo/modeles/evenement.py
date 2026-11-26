"""Événements du journal : une date et une heure facultative."""

from datetime import date, time

from bujo.exceptions import ErreurDateInvalide
from bujo.modeles.entree import Entree


class Evenement(Entree):
    """Événement du journal : quelque chose qui a lieu à une date donnée."""

    def __init__(self, nom: str, date_evenement: date,
                 heure_evenement: time | None = None,
                 description: str = "",
                 date_log: date | None = None) -> None:
        """Initialise un événement.

        :param nom: nom court de l'événement, non vide.
        :param date_evenement: jour où l'événement a lieu.
        :param heure_evenement: heure de l'événement, facultative.
        :param description: texte libre, facultatif.
        :param date_log: date du log de l'événement ; par défaut, la date
            de l'événement.
        :raises ErreurDateInvalide: si la date ou l'heure n'a pas le bon
            type.
        """
        date_evenement = self._valider_date(date_evenement, "date_evenement")
        if heure_evenement is not None and not isinstance(heure_evenement,
                                                          time):
            raise ErreurDateInvalide(
                "heure_evenement doit être une heure (datetime.time), "
                f"et non {type(heure_evenement).__name__}."
            )
        if date_log is None:
            date_log = date_evenement
        super().__init__(nom, description, date_log)
        self._date_evenement: date = date_evenement
        self._heure_evenement: time | None = heure_evenement

    @property
    def date_evenement(self) -> date:
        """Jour où l'événement a lieu."""
        return self._date_evenement

    @property
    def heure_evenement(self) -> time | None:
        """Heure de l'événement, ou None si elle n'est pas précisée."""
        return self._heure_evenement

    def symbole(self) -> str:
        """Renvoie le symbole d'un événement : un cercle."""
        return "○"

    def __str__(self) -> str:
        """Renvoie l'événement avec sa date, et son heure si elle existe."""
        quand = self._date_evenement.strftime("%d/%m/%Y")
        if self._heure_evenement is not None:
            quand += " à " + self._heure_evenement.strftime("%H:%M")
        return f"{super().__str__()} ({quand})"
