import os

ASSISTANT_NAME = "potter"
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