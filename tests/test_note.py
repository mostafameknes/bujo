"""Tests de la classe Note et de l'égalité entre entrées."""

import pytest

from bujo import ErreurBujo, ErreurNomVide, Note, Tache


def test_symbole_note():
    """Le symbole d'une note est un tiret."""
    assert Note("Code wifi : 1234").symbole() == "–"


def test_affichage_note():
    """Une note s'affiche avec son tiret puis son texte."""
    assert str(Note("Penser au parapluie")) == "– Penser au parapluie"


def test_description_facultative():
    """La description d'une note est vide par défaut."""
    assert Note("Idée").description == ""


def test_description_non_chaine_leve_type_error():
    """Une description qui n'est pas une chaîne lève TypeError."""
    with pytest.raises(TypeError):
        Note("Idée", description=["pas", "une", "chaîne"])


def test_note_sans_etat():
    """Une note n'a pas de cycle de vie : on ne peut pas la migrer."""
    note = Note("Idée")
    assert not hasattr(note, "etat")
    assert not hasattr(note, "terminer")


def test_egalite_par_identifiant():
    """Deux entrées sont égales seulement si elles ont le même identifiant."""
    note = Note("Idée")
    assert note == note
    assert note != Note("Idée")
    assert len({note, note, Note("Idée")}) == 2


def test_comparaison_avec_autre_type():
    """Comparer une entrée à autre chose qu'une entrée renvoie False."""
    assert Note("Idée") != "Idée"


def test_entrees_de_types_differents_jamais_egales():
    """Une tâche et une note de même nom sont deux entrées différentes."""
    assert Tache("Idée") != Note("Idée")


def test_toutes_les_erreurs_heritent_de_erreur_bujo():
    """Un seul except ErreurBujo suffit à intercepter les erreurs du projet."""
    with pytest.raises(ErreurBujo):
        Note("")
    assert issubclass(ErreurNomVide, ErreurBujo)
