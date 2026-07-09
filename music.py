import pyautogui

from speech import speak
from utils.logger import logger


def music_control(command):
    """Handle media playback controls."""

    try:

        if "pause music" in command or command == "pause":

            logger.info("Music pause requested")

            pyautogui.press("playpause")

            speak("Music paused.")

            return True

        elif (
            "play music" in command
            or "resume music" in command
        ):

            logger.info("Music play requested")

            pyautogui.press("playpause")

            speak("Playing music.")

            return True

        elif "next song" in command or command == "next":

            logger.info("Next track requested")

            pyautogui.press("nexttrack")

            speak("Skipping to the next song.")

            return True

        elif (
            "previous song" in command
            or command == "previous"
        ):

            logger.info("Previous track requested")

            pyautogui.press("prevtrack")

            speak("Playing the previous song.")

            return True

        elif (
            "stop music" in command
            or "stop song" in command
        ):

            logger.info("Music stop requested")

            pyautogui.press("playpause")

            speak("Music stopped.")

            return True

    except Exception:

        logger.exception("Music control failed")

        speak("I couldn't control the music.")

        return True

    return False