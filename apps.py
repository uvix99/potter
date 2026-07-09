import os

from config import apps, RESERVED_COMMANDS, app_processes
from speech import speak
from utils.logger import logger


def open_app(command):

    if not command.startswith("open "):
        return False

    app_name = command.replace("open ", "").strip()

    if app_name not in apps:
        return False

    logger.info(f"Opening registered application: {app_name}")

    speak(f"Opening {app_name}")

    try:

        os.startfile(apps[app_name])

        logger.info(f"{app_name} opened successfully")

    except Exception:

        logger.exception(f"Failed to open {app_name}")

        speak("I couldn't open that application.")

    return True


def open_any_app(command):

    if not command.startswith("open "):
        return False

    app_name = command.replace("open ", "").strip()

    if app_name in RESERVED_COMMANDS:
        return False

    logger.info(f"Attempting generic application launch: {app_name}")

    try:

        speak(f"Opening {app_name}")

        result = os.system(f'start "" "{app_name}"')

        if result != 0:
            logger.warning(
                f"Generic application launch returned code {result}"
            )

        else:
            logger.info(f"{app_name} launched successfully")

    except Exception:

        logger.exception(f"Failed to launch {app_name}")

        speak("Could not open application")

    return True


def close_app(command):

    if not command.startswith("close "):
        return False

    app_name = command.replace("close ", "").strip()

    if app_name not in app_processes:

        logger.info(f"Unknown application requested: {app_name}")

        speak("I don't know that application.")

        return True

    logger.info(f"Closing application: {app_name}")

    speak(f"Closing {app_name}")

    try:

        os.system(
            f'taskkill /F /IM "{app_processes[app_name]}" >nul 2>&1'
        )

        logger.info(f"{app_name} closed successfully")

    except Exception:

        logger.exception(f"Failed to close {app_name}")

        speak("Unable to close the application.")

    return True