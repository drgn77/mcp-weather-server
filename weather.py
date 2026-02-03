import os

import requests
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
load_dotenv()

mcp = FastMCP()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
OPENWEATHER_URL = os.getenv("OPENWEATHER_URL")


@mcp.tool()
def get_weather(city: str) -> str:
    """
    Fetch the current weather from OpenWeatherMap API for a given city.
    Returns: temp, feels_like, humidity, wind speed, description.
    """
    try:
        params = {
            "q": city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",
            "lang": "en",
        }

        response = requests.get(OPENWEATHER_URL, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200 or "weather" not in data:
            return f"Could not fetch weather for '{city}'."

        location = data.get("name", city)
        desc = data["weather"][0]["description"].capitalize()

        main = data.get("main", {})
        wind = data.get("wind", {})

        temp = main.get("temp")
        feels = main.get("feels_like")
        humidity = main.get("humidity")
        wind_speed = wind.get("speed")

        parts = [f"{location}: {desc}"]
        if temp is not None:
            parts.append(f"Temp: {temp}°C")
        if feels is not None:
            parts.append(f"Feels like: {feels}°C")
        if humidity is not None:
            parts.append(f"Humidity: {humidity}%")
        if wind_speed is not None:
            parts.append(f"Wind: {wind_speed} m/s")

        return " | ".join(parts)

    except Exception as e:
        return f"Error fetching weather: {str(e)}"



if __name__ == "__main__":
    mcp.run(transport="stdio")