import os
from speech import speak
from config import apps, RESERVED_COMMANDS, app_processes


def open_app(command):
    print("DEBUG Command:", command)

    if not command.startswith("open "):
        return False

    app_name = command.replace("open ", "").strip()

    if app_name in apps:
        print("DEBUG: Before speak")

        speak(f"Opening {app_name}")

        print("DEBUG: After speak")

        os.startfile(apps[app_name])

        print("DEBUG: After startfile")

        return True

    return False


def open_any_app(command):

    if command.startswith("open "):

        app_name = command.replace("open ", "").strip()

        if app_name in RESERVED_COMMANDS:
            return False

        try:
            speak(f"Opening {app_name}")

            result = os.system(f'start "" "{app_name}"')

            print("DEBUG Result:", result)

            return True

        except Exception as e:
            print("ERROR:", e)
            speak("Could not open application")

    return False


def close_app(command):

    if command.startswith("close "):

        app_name = command.replace("close ", "").strip()

        if app_name in app_processes:

            speak(f"Closing {app_name}")

            os.system(
                f'taskkill /F /IM "{app_processes[app_name]}" >nul 2>&1'
            )

            return True

        else:
            speak("I don't know that application.")
            return True

    return False