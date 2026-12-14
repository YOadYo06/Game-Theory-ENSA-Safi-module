# Point d'avancement — Semaine 5 (S5)

**Projet 1 — Solveur de Nash m×n et duopoles (Cournot, Bertrand) — Groupe 1**
Présenté par : Fatine · Durée : 10 minutes · Appui : Gantt réalisé.

## 1. Objectif de la semaine
Exécuter le protocole complet : 20 jeux aléatoires + 5 énoncés × 2 modèles.

## 2. Résultats
| Taille | Équilibres (moy.) | Temps moyen |
|---|---|---|
| 2×2 | 1,10 | ≈ 0,9 ms |
| 3×3 | 1,60 | ≈ 5,0 ms |
| 4×4 | 2,10 | ≈ 15,4 ms |

| Modèle | Appels | Outil pertinent | Arguments | Durée moy. |
|---|---|---|---|---|
| llama3.1 | 5/5 | 4/5 | 4/4 | 70,1 s |
| llama3.2:3b | 5/5 | 4/5 | 3/4 | 37,8 s |

## 3. Travail par rôle (après rotation)
- **Fatine** — analyse des écarts.
- **Youness** — banc d'essai agent + `exp_agent.csv`.
- **Ikram** — 20 jeux + figure.
- **Hiba** — notebook 03 + reproductibilité.

## 4. Livrable démontrable
`exp_jeux.csv` + `fig_exp_jeux.png` + `exp_agent.csv`.

## 5. Écarts à la théorie
Sur-appel des LLM sur l'énoncé conceptuel ; le solveur, lui, reste robuste.

## 6. Plan S6
Tests finaux + rapport à 80 %.

## 7. Commits
- `[Youness] Protocole agent 5 enonces x 2 modeles + exp_agent.csv`
- `[Ikram] 20 jeux aleatoires : exp_jeux.csv + figure`
- `[Hiba] Notebook 03 experiences + tests de reproductibilite`
- `[Fatine] Section Resultats + analyse des ecarts`
