# Real-Time Weather Data Pipeline

Pipeline de Data Engineering qui collecte chaque heure les données
météo de Rabat, Casablanca, Paris et Londres, les transforme avec
PySpark et les charge dans BigQuery.

## Technologies
Python, Open-Meteo API, Apache Airflow, PySpark, Docker, BigQuery, SQL

## Attribution
Weather data by Open-Meteo.com
## Architecture

```mermaid
flowchart TD
    A[Open-Meteo API] --> B[Python : extraction]
    B --> C[Airflow : orchestration]
    C --> D[PySpark : nettoyage et transformation]
    D --> E[Data Lake : fichiers Parquet]
    E --> F[BigQuery : data warehouse]
    F --> G[SQL et dashboard]
```
## Avancement
- [x] Extraction des données Open-Meteo (4 villes)
- [x] Retry, logs et validation des réponses
- [x] Tests unitaires
- [ ] Transformation PySpark
- [ ] Orchestration Airflow
- [ ] Chargement BigQuery