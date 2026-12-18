
import requests


def get_weather(city: str) -> str:
    """Get current weather for a city using Open-Meteo."""

    try:
        # 1. Find city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=15
        )
        geo_response.raise_for_status()

        geo_data = geo_response.json()
        results = geo_data.get("results")

        if not results:
            return f"City '{city}' was not found."

        location = results[0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]
        country = location.get("country", "")

        # 2. Get current weather
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
                "timezone": "auto"
            },
            timeout=15
        )
        weather_response.raise_for_status()

        current = weather_response.json()["current"]

        return (
            f"Weather in {city_name}, {country}\n"
            f"Temperature: {current['temperature_2m']}°C\n"
            f"Feels like: {current['apparent_temperature']}°C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Wind speed: {current['wind_speed_10m']} km/h\n"
            f"Weather code: {current['weather_code']}"
        )

    except requests.RequestException as error:
        return f"Weather service error: {error}"
    except (KeyError, ValueError, IndexError) as error:
        return f"Could not process weather data: {error}"
