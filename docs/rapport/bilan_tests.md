# Bilan des tests - Projet 1, Groupe 1

Semaine 7 (S7) - Role : Testeur / Experimentateur.

Suite complete : **32 tests**, tous au vert.

Commande de verification :

```bash
python -m pytest -q
```

| Fichier | Tests | Ce qui est verifie |
|---|---:|---|
| `tests/test_jeux.py` | 13 | solveur : Nash pur/mixte, PFC, Cournot, Bertrand |
| `tests/test_hors_ligne.py` | 12 | outils de l'agent sans LLM |
| `tests/test_limites.py` | 6 | cas limites : 1x1, gains negatifs, monopole |
| `tests/test_recapitulatif.py` | 1 | non-regression des 4 resultats du cours |
| **Total** | **32** | |

## `tests/test_jeux.py`

- `test_est_nash_accepte_et_rejette`
- `test_est_nash_tolere_les_flottants`
- `test_equilibres_nash_purs_dilemme`
- `test_dilemme_un_seul_equilibre`
- `test_bataille_trois_equilibres`
- `test_pierre_feuille_ciseaux_uniforme`
- `test_tous_les_equilibres_passent_est_nash`
- `test_enumeration_tailles_differentes_refusee`
- `test_cournot_formules_du_cours`
- `test_cournot_n_firmes`
- `test_cournot_grille_retrouve_q_etoile`
- `test_meilleure_reponse_converge_vitesse_un_demi`
- `test_bertrand_paradoxe`

## `tests/test_hors_ligne.py`

- `test_deux_nouveaux_outils_exportes`
- `test_resoudre_bimatrice_dilemme`
- `test_resoudre_bimatrice_bataille_mixte`
- `test_resoudre_bimatrice_accepte_chaine_json`
- `test_resoudre_bimatrice_chaine_json_invalide`
- `test_schema_outil_accepte_liste_ou_chaine`
- `test_resoudre_bimatrice_tailles_incompatibles`
- `test_resoudre_bimatrice_plafond`
- `test_cournot_outil`
- `test_cournot_plafond`
- `test_cournot_entree_invalide`
- `test_executer_outil_compatible_langchain_et_shim`

## `tests/test_limites.py`

- `test_matrice_1x1_equilibre_unique`
- `test_equilibres_purs_matrice_1x1`
- `test_jeu_somme_nulle_matching_pennies`
- `test_gains_negatifs_acceptes`
- `test_cournot_monopole_n_egal_1`
- `test_cournot_converge_vers_concurrence_parfaite`

## `tests/test_recapitulatif.py`

- `test_les_quatre_resultats_du_cours`
