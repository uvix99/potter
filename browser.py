import webbrowser
from speech import speak
from config import websites


def open_website(command):
    for site in websites:
        if site in command:
            speak(f"Opening {site}")
            webbrowser.open(websites[site])
            return True
    return False


def google_search(command):
    if "search" in command:

        query = command.replace("search", "").strip()

        if query:
            speak(f"Searching for {query}")

            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )

            return True

    return False