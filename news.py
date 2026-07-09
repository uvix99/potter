import requests
from config import NEWS_API_KEY

from config import NEWS_API_KEY
from speech import speak
from utils.logger import logger


def get_news(command):

    if "news" not in command:
        return False

    logger.info("Fetching latest news")

    url = (
        f"https://gnews.io/api/v4/top-headlines"
        f"?country=in"
        f"&lang=en"
        f"&max=5"
        f"&apikey={NEWS_API_KEY}"
    )

    try:

        response = requests.get(url, timeout=5)
        response.raise_for_status()

        data = response.json()

        articles = data.get("articles", [])

        if not articles:
            logger.warning("No news articles returned")
            speak("I couldn't find any news.")
            return True

        logger.info(f"Fetched {len(articles)} news articles")

        speak("Here are today's top headlines.")

        for article in articles:

            title = article.get("title")

            if title:
                logger.info(f"Headline: {title}")
                speak(title)

        return True

    except Exception:

        logger.exception("News API Error")

        speak("Unable to fetch the news.")

        return True