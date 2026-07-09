import pyautogui

from speech import speak
from utils.logger import logger


def volume_control(command):
    """Handle system volume controls."""

    try:

        if "volume up" in command:

            logger.info("Volume up requested")

            for _ in range(5):
                pyautogui.press("volumeup")

            speak("Volume increased")

            return True

        elif "volume down" in command:

            logger.info("Volume down requested")

            for _ in range(5):
                pyautogui.press("volumedown")

            speak("Volume decreased")

            return True

        elif "mute" in command and "unmute" not in command:

            logger.info("Mute requested")

            pyautogui.press("volumemute")

            speak("Volume muted")

            return True

        elif "unmute" in command:

            logger.info("Unmute requested")

            pyautogui.press("volumemute")

            speak("Volume unmuted")

            return True

    except Exception:

        logger.exception("Volume control failed")

        speak("I couldn't change the volume.")

        return True

    return False