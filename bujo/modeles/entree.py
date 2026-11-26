"""Classe abstraite Entree, base commune de toutes les entrées."""

from abc import ABC, abstractmethod
from datetime import date, datetime
from uuid import UUID, uuid4

from bujo.exceptions import ErreurDateInvalide, ErreurNomVide


class Entree(ABC):
    """Entrée du journal : base commune des tâches, événements et notes.

    Une entrée est identifiée par un identifiant unique (UUID) et non par
    son nom : deux entrées peuvent porter le même nom, et une tâche
    réapparaît de jour en jour par migration.

    La classe est abstraite : chaque sous-classe doit fournir son symbole
    du rapid logging en redéfinissant ``symbole()``.
    """

    def __init__(self, nom: str, description: str = "",
                 date_log: date | None = None) -> None:
        """Initialise une entrée.

        :param nom: nom court de l'entrée, non vide.
        :param description: texte libre, facultatif.
        :param date_log: date du log auquel l'entrée appartient ;
            la date du jour par défaut.
        :raises ErreurNomVide: si le nom est vide ou ne contient que des
            espaces.
        :raises ErreurDateInvalide: si ``date_log`` n'est pas une date.
        """
        self._identifiant: UUID = uuid4()
        self._date_creation: datetime = datetime.now()
        self.nom = nom
        self.description = description
        if date_log is None:
            date_log = date.today()
        self._date_log: date = self._valider_date(date_log, "date_log")

    @staticmethod
    def _valider_date(valeur: object, champ: str) -> date:
        """Vérifie qu'une valeur est une date (et non un datetime).

        Un log correspond à une journée : un ``datetime``, qui porte aussi
        une heure, est refusé pour éviter toute ambiguïté.

        :param valeur: valeur à vérifier.
        :param champ: nom du champ, repris dans le message d'erreur.
        :raises ErreurDateInvalide: si la valeur n'est pas une date.
        """
        if isinstance(valeur, datetime) or not isinstance(valeur, date):
            raise ErreurDateInvalide(
                f"{champ} doit être une date (datetime.date), "
                f"et non {type(valeur).__name__}."
            )
        return valeur

    @property
    def identifiant(self) -> UUID:
        """Identifiant unique de l'entrée, généré à la création."""
        return self._identifiant

    @property
    def nom(self) -> str:
        """Nom court de l'entrée."""
        return self._nom

    @nom.setter
    def nom(self, valeur: str) -> None:
        """Enregistre le nouveau nom, après validation.

        :raises TypeError: si le nom n'est pas une chaîne.
        :raises ErreurNomVide: si le nom est vide ou ne contient que des
            espaces.
        """
        if not isinstance(valeur, str):
            raise TypeError("Le nom doit être une chaîne de caractères.")
        if not valeur.strip():
            raise ErreurNomVide("Le nom d'une entrée ne peut pas être vide.")
        self._nom = valeur.strip()

    @property
    def description(self) -> str:
        """Texte libre qui complète le nom."""
        return self._description

    @description.setter
    def description(self, valeur: str) -> None:
        """Enregistre la nouvelle description.

        :raises TypeError: si la description n'est pas une chaîne.
        """
        if not isinstance(valeur, str):
            raise TypeError(
                "La description doit être une chaîne de caractères.")
        self._description = valeur.strip()

    @property
    def date_creation(self) -> datetime:
        """Date et heure de création de l'entrée."""
        return self._date_creation

    @property
    def date_log(self) -> date:
        """Date du log auquel l'entrée appartient."""
        return self._date_log

    @abstractmethod
    def symbole(self) -> str:
        """Renvoie le symbole du rapid logging de cette entrée."""

    def __str__(self) -> str:
        """Renvoie l'entrée telle qu'elle s'écrit dans le journal."""
        return f"{self.symbole()} {self.nom}"

    def __repr__(self) -> str:
        """Renvoie une représentation utile pour le débogage."""
        return (f"{type(self).__name__}(nom={self.nom!r}, "
                f"identifiant={self.identifiant})")

    def __eq__(self, autre: object) -> bool:
        """Compare deux entrées par leur identifiant, et non par leur nom."""
        if not isinstance(autre, Entree):
            return NotImplemented
        return self.identifiant == autre.identifiant

    def __hash__(self) -> int:
        """Renvoie un hash cohérent avec l'égalité par identifiant."""
        return hash(self.identifiant)
