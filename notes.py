import datetime
import os

from utils.logger import logger

NOTES_FOLDER = "notes"

# Create notes folder if it doesn't exist
os.makedirs(NOTES_FOLDER, exist_ok=True)


def save_note(text):
    """Save a note to a timestamped text file."""

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = os.path.join(
        NOTES_FOLDER,
        f"note_{timestamp}.txt"
    )

    try:

        with open(filename, "w", encoding="utf-8") as file:
            file.write(text)

        logger.info(f"Note saved: {filename}")

        return filename

    except Exception:

        logger.exception("Failed to save note")

        return None


def get_latest_note():
    """Return the contents of the latest saved note."""

    try:

        files = [
            f for f in os.listdir(NOTES_FOLDER)
            if f.endswith(".txt")
        ]

        if not files:

            logger.info("No notes found")

            return None

        latest = max(files)

        filepath = os.path.join(NOTES_FOLDER, latest)

        with open(filepath, "r", encoding="utf-8") as file:

            logger.info(f"Reading note: {latest}")

            return file.read()

    except Exception:

        logger.exception("Failed to read latest note")

        return None


def open_notes_folder():
    """Open the notes folder in File Explorer."""

    try:

        os.startfile(NOTES_FOLDER)

        logger.info("Notes folder opened")

    except Exception:

        logger.exception("Failed to open notes folder")