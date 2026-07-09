import os
from dotenv import load_dotenv

load_dotenv()

def require_env(name):
    value = os.getenv(name)

    if not value:
        raise RuntimeError(f"Environment variable '{name}' is missing.")

    return value

ASSISTANT_NAME = "potter"

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")


REPEAT_MESSAGE = "Pardon me, could you repeat that?"

apps = {
    "chrome": "chrome",
    "notepad": "notepad",
    "calculator": "calc",
    "vs code": "code",
    "paint": "mspaint",
    "spotify": "spotify",
}

folders = {
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
}

websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "whatsapp": "https://web.whatsapp.com"
}
RESERVED_COMMANDS = [
    "camera",
    "screenshot",
    "battery",
    "volume",
]
app_processes = {
    "chrome": "chrome.exe",
    "notepad": "notepad.exe",
    "calculator": "CalculatorApp.exe",
    "paint": "mspaint.exe",
    "spotify": "Spotify.exe",
    "vs code": "Code.exe"
}

WEATHER_API_KEY = "f0c7aea30f7e2328433e62745a3b5b0c"

DEFAULT_CITY = "Bangalore"

NEWS_API_KEY = "8b9efd8bab1bccf9cd1cb9ee8d11235d"