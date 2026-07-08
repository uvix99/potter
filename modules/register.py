import camera
import screenshot

from modules.weather import get_weather
from news import get_news
from music import music_control
from system import system_control
from browser import open_website, google_search
from apps import open_app, close_app, open_any_app
from folders import open_folder
from volume import volume_control


def register_commands(router):
    router.register_many(
        get_weather,
        get_news,
        music_control,
        system_control,
        screenshot.take_screenshot,
        camera.camera_control,
        open_website,
        google_search,
        open_app,
        close_app,
        open_any_app,
        open_folder,
        volume_control,
    )