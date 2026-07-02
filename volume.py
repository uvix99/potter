import pyautogui

from speech import speak


def volume_control(command):

    if "volume up" in command:

        for _ in range(5):
            pyautogui.press("volumeup")

        speak("Volume increased")

        return True

    elif "volume down" in command:

        for _ in range(5):
            pyautogui.press("volumedown")

        speak("Volume decreased")

        return True

    elif "mute" in command:

        pyautogui.press("volumemute")

        speak("Volume muted")

        return True

    elif "unmute" in command:

        pyautogui.press("volumemute")

        speak("Volume unmuted")

        return True

    return False