"""Tests de la classe Evenement."""

from datetime import date, datetime, time

import pytest

from bujo import Evenement
from bujo.exceptions import ErreurDateInvalide, ErreurNomVide

JOUR = date(2026, 12, 3)


def test_evenement_avec_heure():
    """Un événement garde sa date et son heure."""
    evenement = Evenement("Point projet", JOUR, time(14, 30))
    assert evenement.date_evenement == JOUR
    assert evenement.heure_evenement == time(14, 30)


def test_heure_facultative():
    """L'heure d'un événement est facultative."""
    assert Evenement("Anniversaire", JOUR).heure_evenement is None


def test_date_log_par_defaut_date_evenement():
    """Sans date_log, l'événement est rangé dans le log de son jour."""
    assert Evenement("Point projet", JOUR).date_log == JOUR


def test_date_log_explicite():
    """Un événement peut être noté dans le log d'un autre jour."""
    evenement = Evenement("Point projet", JOUR, date_log=date(2026, 11, 26))
    assert evenement.date_log == date(2026, 11, 26)


@pytest.mark.parametrize("valeur", ["2026-12-03", datetime(2026, 12, 3), None])
def test_date_evenement_invalide_leve_erreur(valeur):
    """La date d'un événement doit être une date."""
    with pytest.raises(ErreurDateInvalide):
        Evenement("Point projet", valeur)


def test_heure_invalide_leve_erreur():
    """L'heure d'un événement doit être un datetime.time."""
    with pytest.raises(ErreurDateInvalide):
        Evenement("Point projet", JOUR, "14:30")


def test_nom_vide_leve_erreur():
    """La validation du nom est héritée de Entree."""
    with pytest.raises(ErreurNomVide):
        Evenement(" ", JOUR)


def test_symbole_evenement():
    """Le symbole d'un événement est un cercle."""
    assert Evenement("Point projet", JOUR).symbole() == "○"


def test_affichage_avec_et_sans_heure():
    """L'affichage montre la date, et l'heure si elle est connue."""
    assert str(Evenement("Point", JOUR, time(9, 5))) == (
        "○ Point (03/12/2026 à 09:05)")
    assert str(Evenement("Point", JOUR)) == "○ Point (03/12/2026)"
