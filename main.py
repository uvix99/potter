import speech_recognition as sr
import time
import re
import camera

from config import ASSISTANT_NAME, REPEAT_MESSAGE

from speech import speak, listen, recognizer
from command_router import CommandRouter
from handlers.notes_handler import handle_notes
from modules.register import register_commands
from handlers.reminder_handler import handle_reminders

from notes import (
    save_note,
    get_latest_note,
    open_notes_folder,
)

from reminders import set_reminder

from system import (
    tell_time,
    tell_date,
    battery_status,
)

# -------------------------------
# Initialize Router
# -------------------------------

router = CommandRouter()
register_commands(router)

# -------------------------------
# Startup
# -------------------------------

with sr.Microphone() as source:
    print("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

speak(f"Hello Yuvraj. I am {ASSISTANT_NAME}.")
time.sleep(2)

# -------------------------------
# Main Loop
# -------------------------------

try:

    while True:

        command = listen()

        if not command:
            time.sleep(0.5)
            continue

        # Let router handle simple commands
        if router.handle(command):
            continue

        # ---------------- EXIT ----------------

        if "exit" in command:

            if camera.camera_running:
                camera.camera_running = False

            if (
                camera.camera_thread
                and camera.camera_thread.is_alive()
            ):
                camera.camera_thread.join(timeout=2)

            speak("Goodbye Yuvraj")
            break

        # ---------------- NOTES ----------------

        elif handle_notes(command):
            pass
        # ---------------- REMINDER ----------------

        elif handle_reminders(command):
            pass
        
        # ---------------- SYSTEM ----------------

        elif "time" in command:
            tell_time()

        elif "date" in command or "today" in command:
            tell_date()

        elif "battery" in command:
            battery_status()

        # ---------------- UNKNOWN ----------------

        else:
            speak(REPEAT_MESSAGE)

except KeyboardInterrupt:
    speak("Goodbye!")