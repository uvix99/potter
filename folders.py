import os

from config import folders
from speech import speak
from utils.logger import logger


def open_folder(command):
    """Open a predefined folder."""

    for folder, path in folders.items():

        if folder in command:

            logger.info(f"Opening folder: {folder}")

            speak(f"Opening {folder}")

            try:

                os.startfile(path)

                logger.info(f"Folder opened successfully: {folder}")

            except Exception:

                logger.exception(f"Failed to open folder: {folder}")

                speak("I couldn't open that folder.")

            return True

    return False