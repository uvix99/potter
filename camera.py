import threading

import cv2

from speech import speak
from utils.logger import logger

camera_running = False
camera_thread = None


def run_camera():
    """Run the camera feed in a background thread."""

    global camera_running

    logger.info("Starting camera")

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():

        logger.error("Unable to access the camera")

        speak("Unable to access the camera")

        camera_running = False

        return

    try:

        while camera_running:

            ret, frame = cap.read()

            if not ret:
                logger.warning("Failed to read camera frame")
                break

            cv2.imshow("Potter Camera", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):

                logger.info("Camera closed using keyboard")

                camera_running = False

                break

    except Exception:

        logger.exception("Camera Error")

    finally:

        cap.release()

        cv2.destroyAllWindows()

        logger.info("Camera stopped")


def camera_control(command):

    global camera_running
    global camera_thread

    if "turn on camera" in command or "open camera" in command:

        if camera_running:

            logger.info("Camera is already running")

            speak("Camera is already running")

            return True

        logger.info("Opening camera")

        speak("Opening camera")

        camera_running = True

        camera_thread = threading.Thread(
            target=run_camera,
            daemon=True
        )

        camera_thread.start()

        return True

    elif "turn off camera" in command or "close camera" in command:

        if not camera_running:

            logger.info("Camera is already off")

            speak("Camera is already off")

            return True

        logger.info("Closing camera")

        speak("Closing camera")

        camera_running = False

        return True

    return False