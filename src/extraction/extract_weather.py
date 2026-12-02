import requests

from src.utils.config import API_URL, CITIES, HOURLY_VARIABLES, REQUEST_TIMEOUT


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


def main():
    city = "Rabat"
    data = fetch_weather(city)

    print(f"Clés du JSON : {list(data.keys())}")

    hourly = data["hourly"]
    print(f"Nombre d'heures reçues : {len(hourly['time'])}")

    print(f"\nLes 3 premières heures pour {city} :")
    for i in range(3):
        print(
            f"{hourly['time'][i]} | "
            f"{hourly['temperature_2m'][i]} °C | "
            f"humidité {hourly['relative_humidity_2m'][i]} % | "
            f"vent {hourly['wind_speed_10m'][i]} km/h | "
            f"pluie {hourly['precipitation'][i]} mm | "
            f"pression {hourly['surface_pressure'][i]} hPa"
        )


if __name__ == "__main__":
    main()