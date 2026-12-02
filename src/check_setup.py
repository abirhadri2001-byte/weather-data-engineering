from src.utils.config import API_URL, CITIES, HOURLY_VARIABLES

print("Configuration OK")
print(f"API : {API_URL}")
print(f"Variables : {', '.join(HOURLY_VARIABLES)}")
for city, coords in CITIES.items():
    print(f"- {city} : {coords['latitude']}, {coords['longitude']}")