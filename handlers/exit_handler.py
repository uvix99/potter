import camera
from speech import speak
from  router_result import RouterResult


def handle_exit(command):

    if "exit" not in command:
        return RouterResult.NOT_HANDLED

    if camera.camera_running:
        camera.camera_running = False

    if (
        camera.camera_thread
        and camera.camera_thread.is_alive()
    ):
        camera.camera_thread.join(timeout=2)

    speak("Goodbye Yuvraj")

    return RouterResult.EXIT