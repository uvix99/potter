import requests
from speech import speak

API_KEY = "8b9efd8bab1bccf9cd1cb9ee8d11235d"


def get_news(command):
    if "news" not in command:
        return False

    url = (
        f"https://gnews.io/api/v4/top-headlines"
        f"?country=in&lang=en&max=5&apikey={API_KEY}"
    )

    try:
        response = requests.get(url)
        data = response.json()

        print(data)  # For debugging

        articles = data.get("articles", [])

        if not articles:
            speak("I couldn't find any news.")
            return True

        speak("Here are today's top headlines.")

        for article in articles:
            title = article["title"]
            print(title)
            speak(title)

    except Exception as e:
        print(e)
        speak("Unable to fetch the news.")

    return True