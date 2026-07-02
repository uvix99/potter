import os
import datetime
import pyautogui

from speech import speak


def take_screenshot(command):

    if "take screenshot" in command:

        folder = os.path.join(os.getcwd(), "Screenshots")

        if not os.path.exists(folder):
            os.makedirs(folder)

        filename = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"

        filepath = os.path.join(folder, filename)

        screenshot = pyautogui.screenshot()

        screenshot.save(filepath)

        speak("Screenshot saved successfully")

        return True

    return False