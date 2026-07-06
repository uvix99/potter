import threading
import time

pending_reminders = []


def set_reminder(task, seconds):

    def reminder():
        time.sleep(seconds)

        pending_reminders.append(task)

    thread = threading.Thread(
        target=reminder,
        daemon=True
    )

    thread.start()