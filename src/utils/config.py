from pathlib import Path

# Dossiers du projet
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CURATED_DIR = DATA_DIR / "curated"

# API Open-Meteo
API_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT = 30  # secondes

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "precipitation",
    "surface_pressure",
]

# Villes à collecter
CITIES = {
    "Rabat": {"latitude": 34.02, "longitude": -6.84},
    "Casablanca": {"latitude": 33.57, "longitude": -7.59},
    "Paris": {"latitude": 48.85, "longitude": 2.35},
    "Londres": {"latitude": 51.51, "longitude": -0.13},
}
# Robustesse des appels API
MAX_RETRIES = 3
RETRY_WAIT_SECONDS = 5