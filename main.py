import speech_recognition as sr
import time

from config import ASSISTANT_NAME, REPEAT_MESSAGE

from speech import speak, listen, recognizer
from command_router import CommandRouter
from modules.register import register_commands
from utils.logger import logger
from router_result import RouterResult

# -------------------------------
# Initialize Router
# -------------------------------

router = CommandRouter()
register_commands(router)

# -------------------------------
# Startup
# -------------------------------

with sr.Microphone() as source:
    logger.info("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

speak(f"Hello Yuvraj. I am {ASSISTANT_NAME}.")
logger.info("Potter Started.")
time.sleep(2)

# -------------------------------
# Main Loop
# -------------------------------

try:

    while True:

        command = listen()

        if not command:
            time.sleep(0.5)
            continue

        result = router.handle(command)

        if result == RouterResult.EXIT:
            break

        if result == RouterResult.NOT_HANDLED:
            speak(REPEAT_MESSAGE)
            
except KeyboardInterrupt:
    speak("Goodbye!")
    logger.info("Potter shutting down.")