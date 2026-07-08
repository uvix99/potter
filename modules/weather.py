import requests

from config import WEATHER_API_KEY, DEFAULT_CITY
from speech import speak


def get_weather(command):

    if "weather" not in command:
        return False

    city = DEFAULT_CITY

    if "in" in command:
        city = command.split("in")[-1].strip()

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={WEATHER_API_KEY}"
        f"&units=metric"
    )

    try:

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:
            speak("I could not find that city.")
            return True

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]

        speak(
            f"The weather in {city} is {description}. "
            f"The temperature is {temperature} degrees Celsius "
            f"with humidity of {humidity} percent."
        )

        return True

    except Exception:
        speak("Unable to get weather information.")

        return True
    
def handle_weather(command):
    if "weather" not in command:
        return False

    get_weather()
    return True