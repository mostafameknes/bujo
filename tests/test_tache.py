"""Tests de la classe abstraite Entree et de la classe Tache."""

from datetime import date, datetime
from uuid import UUID

import pytest

from bujo.exceptions import (
    ErreurDateInvalide,
    ErreurNomVide,
    ErreurTransitionInterdite,
)
from bujo.modeles.entree import Entree
from bujo.modeles.tache import TRANSITIONS_AUTORISEES, EtatTache, Tache


# --- Classe abstraite et identifiant -------------------------------------

def test_entree_est_abstraite():
    """Entree ne peut pas être instanciée : symbole() est abstraite."""
    with pytest.raises(TypeError):
        Entree("x")


def test_identifiant_est_un_uuid():
    """Chaque tâche reçoit un UUID à sa création."""
    assert isinstance(Tache("Courses").identifiant, UUID)


def test_meme_nom_identifiants_differents():
    """Deux tâches de même nom restent deux entrées distinctes."""
    premiere = Tache("Courses")
    seconde = Tache("Courses")
    assert premiere.identifiant != seconde.identifiant
    assert premiere != seconde


def test_identifiant_en_lecture_seule():
    """L'identifiant ne peut pas être modifié après la création."""
    tache = Tache("Courses")
    with pytest.raises(AttributeError):
        tache.identifiant = tache.identifiant


# --- Validation du nom et des dates --------------------------------------

@pytest.mark.parametrize("nom", ["", "   ", "\t\n"])
def test_nom_vide_leve_erreur(nom):
    """Un nom vide ou fait d'espaces lève ErreurNomVide."""
    with pytest.raises(ErreurNomVide):
        Tache(nom)


def test_renommer_avec_nom_vide_leve_erreur():
    """Le setter de nom applique la même validation qu'à la création."""
    tache = Tache("Courses")
    with pytest.raises(ErreurNomVide):
        tache.nom = " "
    assert tache.nom == "Courses"


def test_nom_non_chaine_leve_type_error():
    """Un nom qui n'est pas une chaîne lève TypeError."""
    with pytest.raises(TypeError):
        Tache(42)


def test_nom_et_description_sans_espaces_superflus():
    """Les espaces en début et en fin de nom sont retirés."""
    tache = Tache("  Courses  ", "  lait, pain  ")
    assert tache.nom == "Courses"
    assert tache.description == "lait, pain"


def test_date_log_par_defaut_aujourdhui():
    """Sans date_log, la tâche appartient au log du jour."""
    assert Tache("Courses").date_log == date.today()


def test_date_creation_renseignee():
    """La date de création est un datetime proche de maintenant."""
    avant = datetime.now()
    tache = Tache("Courses")
    assert avant <= tache.date_creation <= datetime.now()


@pytest.mark.parametrize("valeur", ["2026-11-26", datetime(2026, 11, 26)])
def test_date_log_invalide_leve_erreur(valeur):
    """Une chaîne ou un datetime n'est pas accepté comme date de log."""
    with pytest.raises(ErreurDateInvalide):
        Tache("Courses", date_log=valeur)


# --- Cycle de vie ---------------------------------------------------------

def test_nouvelle_tache_est_a_faire():
    """Une tâche est créée à l'état « à faire »."""
    tache = Tache("Courses")
    assert tache.etat is EtatTache.A_FAIRE
    assert tache.est_en_cours()


def test_terminer_tache_a_faire():
    """Terminer une tâche à faire la passe à l'état « terminée »."""
    tache = Tache("Courses")
    tache.terminer()
    assert tache.etat is EtatTache.TERMINEE
    assert not tache.est_en_cours()


def test_abandonner_tache_a_faire():
    """Abandonner une tâche à faire la passe à l'état « abandonnée »."""
    tache = Tache("Courses")
    tache.abandonner()
    assert tache.etat is EtatTache.ABANDONNEE


def test_terminer_tache_abandonnee_leve_erreur():
    """On ne peut pas terminer une tâche abandonnée."""
    tache = Tache("Courses")
    tache.abandonner()
    with pytest.raises(ErreurTransitionInterdite):
        tache.terminer()
    assert tache.etat is EtatTache.ABANDONNEE


def test_terminer_deux_fois_leve_erreur():
    """On ne peut pas terminer une tâche déjà terminée."""
    tache = Tache("Courses")
    tache.terminer()
    with pytest.raises(ErreurTransitionInterdite):
        tache.terminer()


def test_abandonner_tache_terminee_leve_erreur():
    """On ne peut pas abandonner une tâche terminée."""
    tache = Tache("Courses")
    tache.terminer()
    with pytest.raises(ErreurTransitionInterdite):
        tache.abandonner()


def test_seul_a_faire_permet_une_transition():
    """La table des transitions suit docs/conception.md."""
    for etat, cibles in TRANSITIONS_AUTORISEES.items():
        if etat is EtatTache.A_FAIRE:
            assert cibles == set(EtatTache) - {EtatTache.A_FAIRE}
        else:
            assert cibles == frozenset()


# --- Symboles et affichage -----------------------------------------------

@pytest.mark.parametrize("action, symbole", [
    (None, "•"),
    ("terminer", "×"),
    ("abandonner", "•"),
])
def test_symbole_selon_etat(action, symbole):
    """symbole() renvoie le symbole du rapid logging de l'état."""
    tache = Tache("Courses")
    if action is not None:
        getattr(tache, action)()
    assert tache.symbole() == symbole


@pytest.mark.parametrize("etat, symbole", [
    (EtatTache.MIGREE, ">"),
    (EtatTache.PLANIFIEE, "<"),
])
def test_symbole_migree_et_planifiee(etat, symbole):
    """Symboles des états atteints par migrer() et planifier() (semaine 2)."""
    tache = Tache("Courses")
    tache._changer_etat(etat)
    assert tache.symbole() == symbole


def test_affichage_tache_a_faire():
    """Une tâche s'affiche avec son symbole puis son nom."""
    assert str(Tache("Courses")) == "• Courses"


def test_affichage_tache_abandonnee_barree():
    """Le nom d'une tâche abandonnée est barré à l'affichage."""
    tache = Tache("Lait")
    tache.abandonner()
    assert str(tache) == "• L̶a̶i̶t̶"


def test_repr_contient_nom_et_identifiant():
    """repr() aide au débogage : il montre le nom et l'identifiant."""
    tache = Tache("Courses")
    assert "Courses" in repr(tache)
    assert str(tache.identifiant) in repr(tache)
