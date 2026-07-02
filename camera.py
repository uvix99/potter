import cv2
import threading

from speech import speak

camera_running = False
camera_thread = None


def run_camera():

    global camera_running

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():

        speak("Unable to access the camera")

        camera_running = False

        return

    while camera_running:

        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Potter Camera", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):

            camera_running = False

            break

    cap.release()

    cv2.destroyAllWindows()


def camera_control(command):

    global camera_running
    global camera_thread

    if "turn on camera" in command or "open camera" in command:

        if camera_running:

            speak("Camera is already running")

            return True

        speak("Opening camera")

        camera_running = True

        camera_thread = threading.Thread(target=run_camera)

        camera_thread.daemon = True

        camera_thread.start()

        return True

    elif "turn off camera" in command or "close camera" in command:

        if not camera_running:

            speak("Camera is already off")

            return True

        speak("Closing camera")

        camera_running = False

        return True

    return False