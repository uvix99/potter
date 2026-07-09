import datetime
import os

import pyautogui

from speech import speak
from utils.logger import logger


def take_screenshot(command):
    """Capture and save a screenshot."""

    if "take screenshot" not in command:
        return False

    folder = os.path.join(os.getcwd(), "Screenshots")

    try:

        os.makedirs(folder, exist_ok=True)

        filename = (
            datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            + ".png"
        )

        filepath = os.path.join(folder, filename)

        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)

        logger.info(f"Screenshot saved: {filepath}")

        speak("Screenshot saved successfully")

        return True

    except Exception:

        logger.exception("Screenshot capture failed")

        speak("I couldn't take the screenshot.")

        return True