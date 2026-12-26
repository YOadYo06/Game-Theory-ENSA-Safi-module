
# Rapport final — Sources et données expérimentales

Ce dossier contient les sources LaTeX du rapport final, les données expérimentales, les figures et les scripts nécessaires à leur reproduction.

## 1. Organisation du rapport final

Sections attendues (guide, grille d'évaluation) :

1. Introduction et problématique
2. Organisation et planification (Gantt prévisionnel et réalisé, rotation des rôles)
3. Théorie : formules clés, hypothèses et limites
4. Méthodologie : fonctions Python, tests et outils agent
5. Résultats des expériences (tableaux, graphes) et analyse honnête des écarts à la théorie
6. Conclusion et lien avec le cours

> Le rapport final doit contenir le Gantt (section 2) et représenter environ 80 % du travail en S6.

## 2. Description des fichiers

| Fichier | Description |
|---|---|
| `rapport.tex` | Code source LaTeX du rapport final. |
| `rapport.pdf` | Version PDF compilée du rapport. |
| `exp_jeux.csv` | Résultats des expériences sur les jeux aléatoires. |
| `exp_agent.csv` | Résultats des expériences sur les agents utilisant des modèles Ollama. |
| `fig_exp_jeux.png` | Figure comparative des équilibres de Nash et des temps de calcul. |
| `generate_figures.py` | Script de génération des données et des figures relatives aux jeux aléatoires. |
| `S3_mini_rapport.pdf` | Mini-rapport d'avancement de la semaine 3. |

## 3. Données expérimentales

### 3.1. Jeux aléatoires — `exp_jeux.csv`

Ce fichier contient 60 observations correspondant à 20 jeux aléatoires pour chacune des trois dimensions étudiées : 2×2, 3×3 et 4×4.

Les expériences sont générées par la fonction `protocole_jeux_aleatoires` du module `src.experiences`, avec une graine aléatoire fixée à 0.

| Colonne | Signification |
|---|---|
| `taille` | Dimension du jeu carré (m = n). |
| `jeu` | Identifiant du jeu, compris entre 0 et 19 pour chaque taille. |
| `n_equilibres` | Nombre d'équilibres de Nash trouvés par le solveur. |
| `temps_s` | Temps de résolution exprimé en secondes. |

Ces données permettent d'étudier l'évolution du nombre d'équilibres et du coût de calcul lorsque la dimension du jeu augmente.

Les temps mesurés dépendent de l'environnement matériel et logiciel utilisé.

### 3.2. Expériences sur les agents — `exp_agent.csv`

Ce fichier contient 10 observations correspondant à cinq énoncés soumis à deux modèles Ollama : `llama3.1` et `llama3.2:3b`.

| Colonne | Signification |
|---|---|
| `modele` | Modèle de langage utilisé. |
| `enonce` | Identifiant de l'énoncé soumis à l'agent. |
| `repetition` | Numéro de répétition de l'expérience. |
| `outils` | Liste des outils appelés par l'agent. |
| `appel_outil` | Indicateur booléen signalant un appel d'outil. |
| `a_choix` | Indicateur booléen enregistré par le protocole concernant le choix. |
| `duree_s` | Durée de l'exécution en secondes. |

Les outils utilisés dans ces expériences sont `cournot` et `resoudre_bimatrice`.

Ces données permettent de comparer les appels d'outils et les temps d'exécution des deux modèles. Un appel d'outil ne constitue toutefois pas, à lui seul, une preuve de la validité du résultat obtenu.

## 4. Description de la figure expérimentale

### `fig_exp_jeux.png`

Cette figure comporte deux graphiques :

- **Nombre d'équilibres de Nash :** comparaison du nombre moyen et du nombre maximal d'équilibres obtenus pour chaque taille de jeu.
- **Temps de calcul :** comparaison du temps moyen et du temps maximal d'énumération des supports, exprimés en millisecondes.

Les barres représentent les moyennes et les courbes en pointillés représentent les valeurs maximales.

La figure permet d'analyser l'évolution du coût de résolution et du nombre d'équilibres en fonction de la dimension des jeux étudiés.

## 5. Reproduction des résultats

Depuis la racine du dépôt, exécuter :

```bash
python docs/rapport/generate_figures.py
```

Ce script utilise les paramètres suivants :

- Tailles des jeux : 2, 3 et 4.
- Nombre de jeux par taille : 20.
- Graine aléatoire : 0.

Il génère ou actualise les fichiers suivants :

- `docs/rapport/exp_jeux.csv`
- `docs/rapport/fig_exp_jeux.png`

La graine aléatoire garantit la reproductibilité de la génération des jeux. Les temps de calcul peuvent cependant varier selon la machine utilisée.

Les expériences sur les agents sont indépendantes de ce script et sont documentées dans le notebook `notebooks/03_experiences.ipynb`.

## 6. Planification du projet

Les diagrammes de Gantt prévisionnel et réalisé, ainsi que leurs fichiers CSV sources, sont disponibles dans le dossier `docs/gantt/`.

Ils permettent de suivre l'avancement du projet, la répartition des tâches et la rotation des rôles entre les membres du groupe.


## 7. Validation finale des données (S7)

La vérification finale a été réalisée le 26 décembre 2026
afin de contrôler la cohérence des données expérimentales
avec les résultats présentés dans le rapport.

### 7.1. Vérification des tests

La suite complète des tests a été exécutée avec pytest.

```text
32 passed in 2.42s
```

### 7.2. Vérification des jeux aléatoires

Les résultats ont été recalculés à partir du fichier
`exp_jeux.csv` avec Pandas.

| Taille | Jeux | Équilibres moyens | Maximum | Temps moyen (ms) |
|---|---:|---:|---:|---:|
| 2x2 | 20 | 1,10 | 3 | 0,90 |
| 3x3 | 20 | 1,60 | 3 | 4,87 |
| 4x4 | 20 | 2,10 | 7 | 15,35 |

Les 60 observations sont présentes et les valeurs calculées
correspondent aux résultats du rapport.

### 7.3. Vérification des expériences sur les agents

| Modèle | Essais | Appels d'outils | Durée moyenne (s) |
|---|---:|---:|---:|
| llama3.1 | 5 | 5 | 70,09 |
| llama3.2:3b | 5 | 5 | 37,83 |

Les 10 observations sont présentes dans le fichier
`exp_agent.csv`.

Les résultats ont été vérifiés à partir des données
enregistrées, sans relancer les modèles Ollama.
L'analyse détaillée des arguments des outils reste
disponible dans le notebook des expériences.

### 7.4. Bilan final

Les tests et les données expérimentales ont été vérifiés.
Les valeurs numériques contrôlées correspondent au rapport.

Le nombre de tests indiqué dans le rapport final doit
être actualisé de 25 à 32.