import json
from datetime import datetime, timezone

import requests

from src.utils.config import (
    API_URL,
    CITIES,
    HOURLY_VARIABLES,
    RAW_DIR,
    REQUEST_TIMEOUT,
)


def fetch_weather(city_name):
    """Appelle l'API Open-Meteo pour une ville et retourne le JSON."""
    coords = CITIES[city_name]
    params = {
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "hourly": ",".join(HOURLY_VARIABLES),
        "timezone": "auto",
    }
    response = requests.get(API_URL, params=params, timeout=REQUEST_TIMEOUT)
    if response.status_code != 200:
        raise RuntimeError(
            f"Erreur API {response.status_code} pour {city_name} : {response.text}"
        )
    return response.json()


def add_metadata(data, city_name, collected_at):
    """Ajoute le nom de la ville et l'horodatage de collecte."""
    data["city"] = city_name
    data["collected_at"] = collected_at.isoformat()
    return data


def save_raw(data, city_name, collected_at):
    """Sauvegarde le JSON brut dans data/raw/ et retourne le chemin."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"weather_{city_name.lower()}_{collected_at:%Y-%m-%d_%Hh}.json"
    path = RAW_DIR / filename
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    return path


def extract_all():
    """Extrait les données de toutes les villes."""
    collected_at = datetime.now(timezone.utc)
    paths = []
    for city in CITIES:
        data = fetch_weather(city)
        data = add_metadata(data, city, collected_at)
        path = save_raw(data, city, collected_at)
        print(f"{city} : fichier enregistré -> {path.name}")
        paths.append(path)
    print(f"Extraction terminée : {len(paths)} fichiers créés.")
    return paths


if __name__ == "__main__":
    extract_all()