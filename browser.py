import webbrowser
from urllib.parse import quote_plus

from speech import speak
from config import websites
from utils.logger import logger


def open_website(command):

    for site, url in websites.items():

        if site in command:

            logger.info(f"Opening website: {site}")

            speak(f"Opening {site}")

            try:
                webbrowser.open(url)
            except Exception:
                logger.exception(f"Failed to open website: {site}")
                speak("I couldn't open the website.")

            return True

    return False


def google_search(command):

    if "search" not in command:
        return False

    query = command.replace("search", "").strip()

    if not query:
        logger.info("Google search requested without a query")
        speak("What would you like me to search for?")
        return True

    logger.info(f"Google search: {query}")

    speak(f"Searching for {query}")

    try:

        encoded_query = quote_plus(query)

        webbrowser.open(
            f"https://www.google.com/search?q={encoded_query}"
        )

    except Exception:
        logger.exception("Google search failed")
        speak("I couldn't perform the search.")

    return True