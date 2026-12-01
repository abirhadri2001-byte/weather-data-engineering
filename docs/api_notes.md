# Notes sur l'API Open-Meteo

URL de base : https://api.open-meteo.com/v1/forecast

## Variables utilisées
| Variable API | Signification | Unité |
|---|---|---|
| temperature_2m | Température à 2 m | °C |
| relative_humidity_2m | Humidité relative | % |
| wind_speed_10m | Vitesse du vent à 10 m | km/h |
| precipitation | Précipitations | mm |
| surface_pressure | Pression atmosphérique | hPa |

## Villes
Rabat (34.02, -6.84), Casablanca (33.57, -7.59),
Paris (48.85, 2.35), Londres (51.51, -0.13)

## Remarques
- Pas de clé API nécessaire.
- Données renvoyées sous forme de listes (une valeur par heure).
- Attribution obligatoire : Weather data by Open-Meteo.com