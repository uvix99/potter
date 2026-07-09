import re
import time

from speech import speak, listen
from reminders import set_reminder
from utils.logger import logger


def handle_reminder(command):

    if "remind me" not in command:
        return False

    logger.info("Reminder creation started")

    speak("What should I remind you about?")

    task = listen()

    if not task:
        logger.info("Reminder task was not recognized")
        speak("I couldn't understand the reminder.")
        return True

    speak("After how many seconds?")
    time.sleep(0.5)

    seconds = listen()

    if not seconds:
        logger.info("Reminder time was not recognized")
        speak("I couldn't understand the time.")
        return True

    try:

        match = re.search(r"\d+", seconds)

        if not match:
            raise ValueError

        seconds = int(match.group())

        set_reminder(task, seconds)

        logger.info(
            f"Reminder created: '{task}' in {seconds} seconds"
        )

        speak(f"Okay. I will remind you in {seconds} seconds.")

    except ValueError:

        logger.warning(f"Invalid reminder time: {seconds}")

        speak("I couldn't understand the time.")

    return True