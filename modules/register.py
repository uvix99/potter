from modules.weather import get_weather
from news import get_news

from apps import open_app, close_app
from browser import open_website, google_search
from folders import open_folder

from music import music_control
from system import system_control
from camera import camera_control
from screenshot import take_screenshot
from volume import volume_control

from handlers.notes_handler import handle_notes
from handlers.reminder_handler import handle_reminder
from handlers.system_handler import handle_system
from handlers.exit_handler import handle_exit


def register_commands(router):
    """Register all Potter command handlers."""

    router.register_many(
        get_weather,
        get_news,
        open_app,
        close_app,
        open_website,
        google_search,
        open_folder,
        music_control,
        system_control,
        camera_control,
        take_screenshot,
        volume_control,
        handle_notes,
        handle_reminder,
        handle_system,
        handle_exit,
    )