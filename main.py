import speech_recognition as sr
import time
import re

from config import ASSISTANT_NAME, REPEAT_MESSAGE

from speech import speak, listen, recognizer
from command_router import CommandRouter

from apps import open_app, open_any_app, close_app
from browser import open_website, google_search
from folders import open_folder
from notes import save_note, get_latest_note, open_notes_folder
from modules.weather import get_weather
from news import get_news
from music import music_control
from reminders import set_reminder

router = CommandRouter()

from modules.register import register_commands

register_commands(router)

from system import (
    tell_time,
    tell_date,
    battery_status,
    system_control
)

from volume import volume_control
from screenshot import take_screenshot
import camera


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
        if router.handle(command):
            continue

        if not command:
            time.sleep(0.5)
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

        elif "take a note" in command or "write a note" in command:

            speak("What should I write?")

            time.sleep(1)

            note = listen()

            if note:
                filename = save_note(note)
                print("Saved:", filename)
                speak("Your note has been saved.")

            else:
                speak("I couldn't understand the note.")

        elif "read my last note" in command or "read last note" in command:

            note = get_latest_note()

            if note:
                speak(note)

            else:
                speak("You don't have any notes yet.")

        elif "open notes folder" in command:

            open_notes_folder()
            speak("Opening notes folder.")

        # ---------------- REMINDERS ----------------

        elif "remind me" in command:

            speak("What should I remind you about?")

            task = listen()

            if not task:
                speak("I couldn't understand the reminder.")
                continue

            speak("After how many seconds?")
            time.sleep(0.5)

            seconds = listen()

            if not seconds:
                speak("I couldn't understand the time.")
                continue

            print("Seconds heard:", seconds)

            try:

                match = re.search(r"\d+", seconds)

                if not match:
                    raise ValueError

                seconds = int(match.group())

                set_reminder(task, seconds)

                speak(f"Okay. I will remind you in {seconds} seconds.")
                time.sleep(1)

            except Exception as e:

                print("Reminder Error:", e)
                speak("I couldn't understand the time.")

        # ---------------- SIMPLE COMMANDS ----------------

        elif open_app(command):
            pass

        elif close_app(command):
            pass

        elif open_folder(command):
            pass

        elif open_website(command):
            pass

        elif google_search(command):
            pass

        #elif get_weather(command):
            #pass

        elif get_news(command):
            pass

        elif music_control(command):
            pass

        elif volume_control(command):
            pass

        elif system_control(command):
            pass

        elif take_screenshot(command):
            pass

        elif camera.camera_control(command):
            pass

        elif "time" in command:
            tell_time()

        elif "date" in command or "today" in command:
            tell_date()

        elif "battery" in command:
            battery_status()

        elif open_any_app(command):
            pass

        else:
            speak(REPEAT_MESSAGE)

except KeyboardInterrupt:
    speak("Goodbye!")