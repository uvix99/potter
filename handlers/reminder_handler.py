import re
import time

from speech import speak, listen
from reminders import set_reminder


def handle_reminders(command):

    if "remind me" not in command:
        return False

    speak("What should I remind you about?")

    task = listen()

    if not task:
        speak("I couldn't understand the reminder.")
        return True

    speak("After how many seconds?")
    time.sleep(0.5)

    seconds = listen()

    if not seconds:
        speak("I couldn't understand the time.")
        return True

    try:

        match = re.search(r"\d+", seconds)

        if not match:
            raise ValueError

        seconds = int(match.group())

        set_reminder(task, seconds)

        speak(f"Okay. I will remind you in {seconds} seconds.")

    except Exception:

        speak("I couldn't understand the time.")

    return True