import time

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
            filename = save_note(note)
            print("Saved:", filename)
            speak("Your note has been saved.")
        else:
            speak("I couldn't understand the note.")

        return True

    elif "read my last note" in command or "read last note" in command:

        note = get_latest_note()

        if note:
            speak(note)
        else:
            speak("You don't have any notes yet.")

        return True

    elif "open notes folder" in command:

        open_notes_folder()
        speak("Opening notes folder.")
        return True

    return False
