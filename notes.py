import os
import datetime

NOTES_FOLDER = "notes"

# Create folder if it doesn't exist
os.makedirs(NOTES_FOLDER, exist_ok=True)


def save_note(text):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(NOTES_FOLDER, f"note_{timestamp}.txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(text)

    return filename

def get_latest_note():
    files = [f for f in os.listdir(NOTES_FOLDER) if f.endswith(".txt")]

    if not files:
        return None

    latest = max(files)

    with open(os.path.join(NOTES_FOLDER, latest), "r", encoding="utf-8") as file:
        return file.read()


def open_notes_folder():
    os.startfile(NOTES_FOLDER)