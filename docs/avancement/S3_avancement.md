# Point d'avancement — Semaine 3 (S3)

**Projet 1 — Solveur de Nash m×n et duopoles (Cournot, Bertrand) — Groupe 1**
Présenté par : Youness · Durée : 10 minutes · Appui : Gantt prévisionnel.

## 1. Objectif de la semaine
Les nouveaux outils fonctionnent seuls, sans LLM.

## 2. Attendu vs réalisé
| Attendu (guide) | État |
|---|---|
| Outils `@tool` testables par `.invoke()` | ✅ `resoudre_bimatrice`, `cournot` |
| Premiers tests pytest | ✅ `tests/test_hors_ligne.py` |
| Section Méthodologie du rapport | ✅ |

## 3. Travail par rôle
- **Fatine** — section Méthodologie du rapport.
- **Youness** — outils finaux + agent LangChain.
- **Ikram** — `experiences.py` + robustesse numérique.
- **Hiba** — tests hors ligne.

## 4. Livrable démontrable
`python -m src.agent_tj_sma` (JSON) ; `python -m pytest -q`.

## 5. Difficultés
`llama3.1` envoie des matrices en chaîne → `Matrice = Union[list, str]` + `json.loads`.

## 6. Plan S4
Agent sur un vrai LLM + rotation des rôles.

## 7. Commits
- `[Youness] Agent LangChain : create_agent + ChatOllama`
- `[Hiba] Tests hors ligne des outils`
- `[Ikram] Protocoles d'experience + robustesse numerique`
- `[Fatine] Section Methodologie du rapport`
