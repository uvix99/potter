import time

from utils.logger import logger
from speech import speak, listen
from notes import (
    save_note,
    get_latest_note,
    open_notes_folder,
)


def handle_notes(command):

    if "take a note" in command or "write a note" in command:

        speak("What should I write?")
        time.sleep(1)

        note = listen()

        if note:
            save_note(note)
            logger.info("Note saved successfully")
            speak("Your note has been saved.")
        else:
            logger.info("User note was not recognized")
            speak("I couldn't understand the note.")

        return True

    elif "read my last note" in command or "read last note" in command:

        logger.info("Reading latest note")

        note = get_latest_note()

        if note:
            speak(note)
        else:
            logger.info("No notes available")
            speak("You don't have any notes yet.")

        return True

    elif "open notes folder" in command:

        logger.info("Opening notes folder")

        open_notes_folder()
        speak("Opening notes folder.")

        return True

    return False