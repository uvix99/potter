from modules.weather import get_weather
from news import get_news

def register_commands(router):
    router.register_many(
        get_weather,
        get_news,
    )
