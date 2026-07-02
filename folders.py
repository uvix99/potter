import os

from speech import speak
from config import folders


def open_folder(command):

    for folder in folders:

        if folder in command:

            speak(f"Opening {folder}")

            os.startfile(folders[folder])

            return True

    return False