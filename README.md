# Technifutur

Ce dépôt rassemble les exercices pratiques et les scripts de démonstration réalisés pendant les cours d'introduction à Python chez Technifutur.

Le projet utilise Python 3.12 et `uv` pour gérer l'environnement virtuel, les dépendances et les commandes Python.

## Technologies

- Python 3.12
- `uv` pour l'environnement et les dépendances
- NumPy
- pandas
- Requests
- pytest

## Contenu du dépôt

```text
technifutur/
├── 00_intro/
│   ├── demo/          # Démonstrations vues pendant les cours
│   │   └── modules/   # Exemple de modules Python
│   └── exercices/     # Exercices pratiques numérotés
├── pyproject.toml     # Configuration et dépendances du projet
├── uv.lock            # Versions verrouillées des dépendances
└── .python-version    # Version Python sélectionnée (3.12)
```

## Thèmes abordés

Les scripts illustrent notamment :

- les entrées utilisateur et les sorties dans le terminal ;
- les fonctions, paramètres et valeurs de retour ;
- les conditions, boucles et filtrage de données ;
- les listes, dictionnaires et structures imbriquées ;
- les fonctions intégrées ;
- les modules standards `random` et `sys` ;
- la gestion des exceptions ;
- les modules locaux ;
- les appels HTTP avec `requests` ;
- les bases de NumPy et pandas.

## Prérequis

- Python 3.12
- [`uv`](https://docs.astral.sh/uv/)

## Installation

Depuis la racine du projet :

```bash
uv sync
```

Cette commande crée ou met à jour l'environnement `.venv` et installe les dépendances de production et de développement définies dans `pyproject.toml`.

## Exécution des scripts

Exécutez un script directement avec `uv` :

```bash
uv run python 00_intro/exercices/01_indoor.py
```

Quelques autres exemples :

```bash
uv run python 00_intro/exercices/15_houses.py
uv run python 00_intro/exercices/18_gpa.py
uv run python 00_intro/demo/house.py
```

Les scripts affichent généralement leur résultat dans le terminal et peuvent demander des informations à l'utilisateur.

### Exemple avec les arguments du programme

La démonstration `request.py` attend un terme de recherche en argument :

```bash
uv run python 00_intro/demo/request.py "python"
```

Elle interroge l'API iTunes et affiche les titres des chansons obtenues.

## Liste des exercices

| Fichier | Sujet principal |
|---|---|
| `01_indoor.py` | Mise en minuscules d'une saisie |
| `02_playback.py` | Transformation d'espaces dans une chaîne |
| `03_faces.py` | Conversion d'émoticônes en texte |
| `04_tip.py` | Calcul de pourboire |
| `05_einstein.py` | Calcul d'énergie avec `E = mc²` |
| `06_deep.py` | Comparaison de chaînes |
| `07_bank.py` | Gestion simple d'une salutation bancaire |
| `08_extensions.py` | Détection d'extensions de fichiers |
| `09_interpreter.py` | Interprétation simple d'opérations arithmétiques |
| `10_meal.py` | Conversion d'une heure en valeur numérique |
| `11_snake_case.py` | Conversion CamelCase vers snake_case |
| `12_coke.py` | Gestion de pièces et de monnaie |
| `13_twttr.py` | Suppression des voyelles |
| `14_nutrition.py` | Recherche d'informations nutritionnelles |
| `15_houses.py` | Filtrage de personnages par maison |
| `16_mario_pyramid.py` | Construction de pyramides ASCII |
| `17_plates.py` | Saisie d'une plaque d'immatriculation |
| `18_gpa.py` | Saisie et gestion de notes |

## Démonstrations

Le dossier `00_intro/demo/` contient des exemples plus libres :

- variables, fonctions et fonctions imbriquées ;
- génération aléatoire ;
- exceptions ;
- utilisation des arguments en ligne de commande ;
- appels HTTP avec Requests ;
- imports et modules locaux ;
- calcul de puissances ;
- structures de données ;
- lecture de données depuis `data.csv`.

## Tests

pytest est configuré comme dépendance de développement :

```bash
uv run pytest
```

Aucun fichier de test n'est actuellement présent dans le dépôt.