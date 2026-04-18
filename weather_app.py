"""
Weather App (Console)
=====================
Uses OpenWeatherMap API to fetch and display:
  - Temperature (C and F)
  - Weather condition / description
  - Humidity (%)
  - Wind speed
  - Feels like temperature

Requirements:
  pip install requests
"""

import sys
import requests
import json

# Force UTF-8 output so emojis/special chars work on Windows terminals
sys.stdout.reconfigure(encoding="utf-8")

# ─────────────────────────────────────────────
#  🔑  Replace with your own API key from:
#      https://openweathermap.org/api
# ─────────────────────────────────────────────
API_KEY = "c4e43ae651b1e7c8b19e14e9fff5dbba"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def kelvin_to_celsius(kelvin: float) -> float:
    """Convert temperature from Kelvin to Celsius."""
    return kelvin - 273.15


def kelvin_to_fahrenheit(kelvin: float) -> float:
    """Convert temperature from Kelvin to Fahrenheit."""
    return (kelvin - 273.15) * 9 / 5 + 32


def get_weather(city: str) -> dict | None:
    """
    Fetch weather data for a given city from OpenWeatherMap API.

    Args:
        city: Name of the city to query.

    Returns:
        Parsed JSON response as a dict, or None on failure.
    """
    params = {
        "q": city,
        "appid": API_KEY,
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        # Raise an HTTPError for bad responses (4xx / 5xx)
        response.raise_for_status()

        # Parse JSON response
        data = json.loads(response.text)
        return data

    except requests.exceptions.ConnectionError:
        print("\n❌  No internet connection. Please check your network.")
    except requests.exceptions.Timeout:
        print("\n❌  Request timed out. Please try again.")
    except requests.exceptions.HTTPError as e:
        status = response.status_code
        if status == 401:
            print("\n❌  Invalid API key. Get one at https://openweathermap.org/api")
        elif status == 404:
            print(f"\n❌  City '{city}' not found. Please check the spelling.")
        else:
            print(f"\n❌  HTTP Error {status}: {e}")
    except requests.exceptions.RequestException as e:
        print(f"\n❌  An error occurred: {e}")

    return None


def display_weather(data: dict) -> None:
    """
    Extract and print weather information from the API response.

    Args:
        data: Parsed JSON weather data from OpenWeatherMap.
    """
    city_name    = data["name"]
    country      = data["sys"]["country"]
    temp_k       = data["main"]["temp"]
    feels_like_k = data["main"]["feels_like"]
    humidity     = data["main"]["humidity"]
    condition    = data["weather"][0]["main"]
    description  = data["weather"][0]["description"].capitalize()
    wind_speed   = data["wind"]["speed"]          # metres per second

    temp_c       = kelvin_to_celsius(temp_k)
    temp_f       = kelvin_to_fahrenheit(temp_k)
    feels_like_c = kelvin_to_celsius(feels_like_k)

    # ── Pretty Output ──────────────────────────────────────
    separator = "-" * 45
    print(f"\n{separator}")
    print(f"  [*] Weather Report -- {city_name}, {country}")
    print(separator)
    print(f"  [~] Condition    : {condition} ({description})")
    print(f"  [T] Temperature  : {temp_c:.1f} C  /  {temp_f:.1f} F")
    print(f"  [?] Feels Like   : {feels_like_c:.1f} C")
    print(f"  [%] Humidity     : {humidity}%")
    print(f"  [>] Wind Speed   : {wind_speed} m/s")
    print(separator)


def main() -> None:
    """Entry point — run the console weather app."""
    print("=================================")
    print("     Console Weather App         ")
    print("=================================")

    if API_KEY == "your_api_key_here":
        print("\n[!] WARNING: You haven't set your API key!")
        print("   1. Visit https://openweathermap.org/api")
        print("   2. Sign up for a free account")
        print("   3. Copy your API key")
        print("   4. Replace 'your_api_key_here' in this script\n")

    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()

        if city.lower() in ("quit", "exit", "q"):
            print("\nGoodbye! Stay weather-aware!\n")
            break

        if not city:
            print("[!] City name cannot be empty. Please try again.")
            continue

        data = get_weather(city)

        if data:
            display_weather(data)

        # Ask if the user wants to search again
        again = input("\nSearch another city? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print("\nGoodbye! Stay weather-aware!\n")
            break


if __name__ == "__main__":
    main()
