import json
import sys
import time
from datetime import datetime, timezone

import requests

from src.utils.config import (
    API_URL,
    CITIES,
    HOURLY_VARIABLES,
    MAX_RETRIES,
    RAW_DIR,
    REQUEST_TIMEOUT,
    RETRY_WAIT_SECONDS,
)
from src.utils.logger import get_logger

logger = get_logger("extraction")

REQUIRED_KEYS = ["time"] + HOURLY_VARIABLES


def validate_response(data, city_name):
    """Vérifie que la réponse contient bien des données horaires."""
    hourly = data.get("hourly") if isinstance(data, dict) else None
    if not hourly:
        raise ValueError(f"Réponse vide ou sans bloc 'hourly' pour {city_name}")
    for key in REQUIRED_KEYS:
        if not hourly.get(key):
            raise ValueError(f"Champ '{key}' manquant ou vide pour {city_name}")


def fetch_weather(city_name):
    """Appelle l'API avec plusieurs tentatives en cas d'échec."""
    coords = CITIES[city_name]
    params = {
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "hourly": ",".join(HOURLY_VARIABLES),
        "timezone": "auto",
    }

    last_error = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(API_URL, params=params, timeout=REQUEST_TIMEOUT)
            response.raise_for_status()   # erreur si code HTTP 4xx ou 5xx
            data = response.json()        # erreur si JSON invalide
            validate_response(data, city_name)
            return data
        except (requests.exceptions.RequestException, ValueError) as error:
            last_error = error
            logger.warning(
                "%s : tentative %d/%d échouée (%s)",
                city_name, attempt, MAX_RETRIES, error,
            )
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_WAIT_SECONDS * attempt)

    raise RuntimeError(
        f"Échec après {MAX_RETRIES} tentatives pour {city_name} : {last_error}"
    )


def add_metadata(data, city_name, collected_at):
    data["city"] = city_name
    data["collected_at"] = collected_at.isoformat()
    return data


def save_raw(data, city_name, collected_at):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"weather_{city_name.lower()}_{collected_at:%Y-%m-%d_%Hh}.json"
    path = RAW_DIR / filename
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    return path


def extract_all():
    """Extrait toutes les villes ; une ville en échec n'arrête pas les autres."""
    collected_at = datetime.now(timezone.utc)
    paths, failed = [], []

    for city in CITIES:
        try:
            data = fetch_weather(city)
            data = add_metadata(data, city, collected_at)
            path = save_raw(data, city, collected_at)
            paths.append(path)
            logger.info("%s : fichier enregistré (%s)", city, path.name)
        except RuntimeError as error:
            logger.error("%s : %s", city, error)
            failed.append(city)

    if failed:
        raise RuntimeError(f"Villes en échec : {', '.join(failed)}")

    logger.info("Extraction terminée : %d fichiers créés", len(paths))
    return paths


def main():
    try:
        extract_all()
    except RuntimeError as error:
        logger.error("Extraction incomplète : %s", error)
        sys.exit(1)   # code de sortie non nul : signale l'échec à Airflow


if __name__ == "__main__":
    main()