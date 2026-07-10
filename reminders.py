import threading
import time

from speech import speak
from utils.logger import logger


def set_reminder(task, seconds):

    def reminder():
        logger.info(f"Reminder scheduled: '{task}' in {seconds} seconds")

        time.sleep(seconds)

        logger.info(f"Reminder triggered: '{task}'")

        speak(f"Reminder. {task}")

    thread = threading.Thread(
        target=reminder,
        daemon=False
    )

    thread.start()