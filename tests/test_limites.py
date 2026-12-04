# -*- coding: utf-8 -*-
"""
test_limites.py - cas limites et robustesse numerique du solveur.

Semaine 3 (S3) - Role : Testeur / Experimentateur.
Ces tests completent test_jeux.py : ils verifient le comportement du solveur
sur les tailles degenerees (1x1), les gains negatifs (jeu a somme nulle) et
les cas extremes de Cournot (monopole, concurrence parfaite).
"""
import numpy as np

from src.jeux import (
    cournot,
    enumeration_supports,
    equilibres_nash_purs,
    est_nash,
)


def test_matrice_1x1_equilibre_unique():
    """Une matrice 1x1 n'a qu'une seule issue possible : c'est un equilibre."""
    A = np.array([[3.0]])
    B = np.array([[5.0]])
    eq = enumeration_supports(A, B)
    assert len(eq) == 1
    x, y = eq[0]
    assert np.allclose(x, [1.0])
    assert np.allclose(y, [1.0])
    assert est_nash(A, B, x, y)


def test_equilibres_purs_matrice_1x1():
    assert equilibres_nash_purs(np.array([[0.0]]), np.array([[0.0]])) == [(0, 0)]


def test_jeu_somme_nulle_matching_pennies():
    """Pile ou face : un seul equilibre, mixte, uniforme (1/2, 1/2)."""
    A = np.array([[1.0, -1.0], [-1.0, 1.0]])
    B = -A
    eq = enumeration_supports(A, B)
    assert len(eq) == 1
    x, y = eq[0]
    assert np.allclose(x, [0.5, 0.5], atol=1e-9)
    assert np.allclose(y, [0.5, 0.5], atol=1e-9)
    assert est_nash(A, B, x, y)


def test_gains_negatifs_acceptes():
    """Le solveur ne suppose pas des gains positifs."""
    A = np.array([[-2.0, -2.0], [-3.0, -1.0]])
    B = np.array([[-2.0, -3.0], [-2.0, -1.0]])
    eq = enumeration_supports(A, B)
    assert eq, "au moins un equilibre attendu"
    for x, y in eq:
        assert est_nash(A, B, x, y)


def test_cournot_monopole_n_egal_1():
    """Avec une seule firme, q* = (a - c) / (2b) : profit de monopole."""
    r = cournot(a=100.0, b=1.0, c=10.0, n=1)
    assert r["quantite_par_firme"] == 45.0
    assert r["quantite_totale"] == 45.0
    assert r["prix"] == 55.0
    assert r["profit_par_firme"] == 2025.0


def test_cournot_converge_vers_concurrence_parfaite():
    """Quand n grandit, le prix de Cournot se rapproche du cout marginal c."""
    prix = [cournot(a=100.0, b=1.0, c=10.0, n=n)["prix"] for n in (1, 5, 50)]
    assert prix[0] > prix[1] > prix[2] > 10.0
    assert prix[2] - 10.0 < 2.0
