import pyautogui
from speech import speak


def music_control(command):

    if "pause music" in command or "pause" in command:
        pyautogui.press("playpause")
        speak("Music paused.")
        return True

    elif "play music" in command or "resume music" in command:
        pyautogui.press("playpause")
        speak("Playing music.")
        return True

    elif "next song" in command or "next" in command:
        pyautogui.press("nexttrack")
        speak("Skipping to the next song.")
        return True

    elif "previous song" in command or "previous" in command:
        pyautogui.press("prevtrack")
        speak("Playing the previous song.")
        return True

    elif "stop music" in command or "stop song" in command:
        pyautogui.press("playpause")
        speak("Music stopped.")
        return True

    return False