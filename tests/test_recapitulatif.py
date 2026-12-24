# -*- coding: utf-8 -*-
"""
test_recapitulatif.py - test de non-regression de fin de projet.

Semaine 6 (S6) - Role : Testeur / Experimentateur.
Un seul test qui rejoue les quatre resultats attendus du cours. Si quelqu'un
touche au solveur et casse un resultat, ce test echoue immediatement.
"""
import numpy as np

from src.jeux import (
    BATAILLE_A,
    BATAILLE_B,
    DILEMME_A,
    DILEMME_B,
    PFC_A,
    PFC_B,
    bertrand,
    cournot,
    enumeration_supports,
)


def test_les_quatre_resultats_du_cours():
    # 1) Dilemme du prisonnier : (Trahir, Trahir) est l'unique equilibre.
    eq = enumeration_supports(DILEMME_A, DILEMME_B)
    assert len(eq) == 1
    x, y = eq[0]
    assert np.allclose(x, [0.0, 1.0])
    assert np.allclose(y, [0.0, 1.0])

    # 2) Bataille des sexes : 3 equilibres, dont le mixte (2/3, 1/3).
    eq = enumeration_supports(BATAILLE_A, BATAILLE_B)
    assert len(eq) == 3
    mixtes = [e for e in eq if np.allclose(e[0], [2 / 3, 1 / 3], atol=1e-9)]
    assert len(mixtes) == 1

    # 3) Pierre-feuille-ciseaux : solution uniforme (1/3, 1/3, 1/3).
    eq = enumeration_supports(PFC_A, PFC_B)
    assert len(eq) == 1
    x, y = eq[0]
    assert np.allclose(x, [1 / 3, 1 / 3, 1 / 3], atol=1e-9)
    assert np.allclose(y, [1 / 3, 1 / 3, 1 / 3], atol=1e-9)

    # 4) Cournot a=100, b=1, c=10 : q* = 30, prix 40, profit 900.
    r = cournot(a=100.0, b=1.0, c=10.0)
    assert r["quantite_par_firme"] == 30.0
    assert r["prix"] == 40.0
    assert r["profit_par_firme"] == 900.0

    # 5) Bertrand symetrique : prix = cout marginal (paradoxe de Bertrand).
    r = bertrand(a=100.0, b=1.0, c=10.0)
    assert r["prix_equilibre"] == 10.0
    assert r["profit_par_firme"] == 0.0
