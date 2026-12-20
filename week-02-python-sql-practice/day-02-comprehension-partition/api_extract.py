# Day 2 and 3: extract weather data from the OpenWeatherMap API.
# The API key is read from an environment variable and is never written in the code.
# Set it first, for example in PowerShell:  $env:OPENWEATHER_API_KEY = "your_key"
import os
import requests

API_KEY = os.environ.get("OPENWEATHER_API_KEY")
URL = "https://api.openweathermap.org/data/2.5/weather"
cities = ["Salem", "Hosur"]


def extract(cities):
    """Return a list of {"city", "temp", "humidity"} dicts, skipping cities that fail."""
    results = []
    for city in cities:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        try:
            response = requests.get(URL, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException:
            print("API failed for", city)
            continue
        data = response.json()
        results.append({
            "city": city,
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
        })
    return results


if __name__ == "__main__":
    print(extract(cities))
