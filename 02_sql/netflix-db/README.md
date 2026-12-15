# Base de données d'exemple Netflix (`netflixdb.sqlite`)

> **Source :** [lerocha/netflixdb](https://github.com/lerocha/netflixdb) (version `v1.0.71`)
> **Fichier :** [`netflixdb.sqlite`](./netflixdb.sqlite)

## Présentation

`netflixdb` est une base de données relationnelle SQLite construite à partir des rapports publics d'engagement Netflix (*Netflix Engagement Report*, 2e semestre 2023 et 1er semestre 2024) ainsi que du classement hebdomadaire *Netflix Global Top 10*. Elle est conçue pour l'apprentissage et la pratique du SQL, de `sqlite3`, de `pandas` et de `SQLModel` / `SQLAlchemy`.

### Volumétrie des tables métier

| Table            | Nombre de lignes | Description                                                                            |
| ---------------- | ---------------: | -------------------------------------------------------------------------------------- |
| `movie`        |           12 226 | Films disponibles sur la plateforme                                                    |
| `tv_show`      |            4 875 | Séries télévisées                                                                  |
| `season`       |            8 900 | Saisons rattachées à une série (`tv_show_id`)                                     |
| `episode`      |                0 | Épisodes rattachés à une saison (`season_id`, table vide dans cette version)      |
| `view_summary` |           38 785 | Statistiques de visionnage (hebdomadaires ou semestrielles) pour un film ou une saison |

> **Note :** La base contient également des tables techniques préfixées par `BATCH_*` (ainsi que `sqlite_sequence`) issues de l'import Spring Batch ayant servi à générer le fichier. Elles peuvent être ignorées lors des exercices.

---

## Modèle relationnel

```mermaid
erDiagram
    tv_show ||--o{ season : "possède (tv_show_id)"
    season ||--o{ episode : "contient (season_id)"
    movie ||--o{ view_summary : "mesuré par (movie_id)"
    season ||--o{ view_summary : "mesuré par (season_id)"

    movie {
        INTEGER id PK
        varchar title
        varchar original_title
        bigint runtime
        boolean available_globally
        date release_date
        varchar locale
        timestamp created_date
        timestamp modified_date
    }

    tv_show {
        INTEGER id PK
        varchar title
        varchar original_title
        boolean available_globally
        date release_date
        varchar locale
        timestamp created_date
        timestamp modified_date
    }

    season {
        INTEGER id PK
        bigint tv_show_id FK
        INTEGER season_number
        varchar title
        varchar original_title
        bigint runtime
        date release_date
        timestamp created_date
        timestamp modified_date
    }

    episode {
        INTEGER id PK
        bigint season_id FK
        INTEGER episode_number
        varchar title
        varchar original_title
        numeric runtime
        date release_date
        timestamp created_date
        timestamp modified_date
    }

    view_summary {
        INTEGER id PK
        bigint movie_id FK
        bigint season_id FK
        varchar duration
        date start_date
        date end_date
        INTEGER hours_viewed
        INTEGER views
        INTEGER view_rank
        INTEGER cumulative_weeks_in_top10
        timestamp created_date
        timestamp modified_date
    }
```

### Détails des tables et colonnes

- **`movie`** : représente un film.
  - `id` : clé primaire (`INTEGER`).
  - `title` (`NOT NULL`), `original_title` : titre principal et titre original éventuel.
  - `runtime` : durée en minutes (`bigint`).
  - `available_globally` : booléen (`0` ou `1`) indiquant une disponibilité mondiale.
  - `release_date` : date de sortie.
  - `locale` : code langue (ex. `en`).
- **`tv_show`** : représente une série TV (mêmes attributs généraux que `movie`, sans `runtime`).
- **`season`** : représente une saison d'une série (`tv_show_id` référence `tv_show.id`).
  - `season_number` : numéro de la saison.
  - `runtime` : durée totale en minutes.
- **`episode`** : structure prévue pour les épisodes d'une saison (`season_id` référence `season.id`), vide dans ce jeu de données (`0` ligne).
- **`view_summary`** : agrégats de visionnage liés soit à un film (`movie_id`), soit à une saison (`season_id`).
  - `duration` : granularité de la période (`'WEEKLY'` ou `'SEMI_ANNUALLY'`).
  - `start_date`, `end_date` : bornes de la période mesurée.
  - `hours_viewed`, `views` : nombre d'heures visionnées et nombre de vues estimé.
  - `view_rank`, `cumulative_weeks_in_top10` : classement et nombre cumulé de semaines dans le Top 10 (renseignés pour les entrées `'WEEKLY'`).

> **Particularité SQLite sur les dates :** les colonnes de type `date` et `timestamp` (`release_date`, `start_date`, `end_date`, `created_date`, `modified_date`) sont stockées sous forme d'entiers Unix en **millisecondes** (ex. `1709856000000`).
>
> - En SQLite : `date(release_date / 1000, 'unixepoch')`
> - En pandas : `pd.to_datetime(df["release_date"], unit="ms")`

---

## Exemples d'utilisation en Python

```python
import sqlite3
import pandas as pd

with sqlite3.connect("netflixdb.sqlite") as conn:
    query = """
    SELECT
        m.title,
        date(m.release_date / 1000, 'unixepoch') AS release_date,
        v.hours_viewed,
        v.views
    FROM view_summary v
    INNER JOIN movie m ON m.id = v.movie_id
    WHERE v.duration = 'SEMI_ANNUALLY'
    ORDER BY v.hours_viewed DESC
    LIMIT 10;
    """
    df = pd.read_sql_query(query, conn)

print(df)
```
