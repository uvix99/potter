import requests

from config import WEATHER_API_KEY, DEFAULT_CITY
from speech import speak
from utils.logger import logger


def get_weather(command):

    if "weather" not in command:
        return False

    city = DEFAULT_CITY

    if "in" in command:
        city = command.split("in")[-1].strip()

    logger.info(f"Fetching weather for {city}")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={WEATHER_API_KEY}"
        f"&units=metric"
    )

    try:

        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()

        if data.get("cod") != 200:
            logger.warning(f"City not found: {city}")
            speak("I could not find that city.")
            return True

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        logger.info(
            f"Weather fetched successfully for {city} "
            f"({temperature}°C, {description})"
        )

        speak(
            f"The weather in {city} is {description}. "
            f"The temperature is {temperature} degrees Celsius "
            f"with humidity of {humidity} percent."
        )

        return True

    except Exception:

        logger.exception("Weather API Error")

        speak("Unable to get weather information.")

        return True