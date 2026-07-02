import speech_recognition as sr

from config import ASSISTANT_NAME, REPEAT_MESSAGE

from speech import speak, listen

from apps import open_app, open_any_app, close_app
from browser import open_website, google_search
from folders import open_folder
from weather import get_weather
from system import (
    tell_time,
    tell_date,
    battery_status,
    system_control
)
from volume import volume_control
from screenshot import take_screenshot
import camera


# Startup Greeting
speak(f"Hello Yuvraj. I am {ASSISTANT_NAME}.")

# Initial microphone calibration
recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)


try:
    while True:

        command = listen()

        if not command:
            continue

        if "exit" in command:

            if camera.camera_running:
                camera.camera_running = False

            if camera.camera_thread and camera.camera_thread.is_alive():
                camera.camera_thread.join(timeout=2)

            speak("Goodbye Yuvraj")
            break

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
        
        elif get_weather(command):
            pass

        elif "time" in command:
            tell_time()

        elif "date" in command:
            tell_date()

        elif "battery" in command:
            battery_status()

        elif volume_control(command):
            pass

        elif system_control(command):
            pass

        elif take_screenshot(command):
            pass

        elif camera.camera_control(command):
            pass

        elif open_any_app(command):
            pass

        else:
            speak(REPEAT_MESSAGE)

except KeyboardInterrupt:
    speak("Goodbye Yuvraj")