import ctypes
import datetime
import os

import psutil

from speech import speak
from utils.logger import logger


def tell_time():
    """Speak the current system time."""

    current_time = datetime.datetime.now().strftime("%I:%M %p")

    logger.info(f"Time requested: {current_time}")

    speak(f"The time is {current_time}")


def tell_date():
    """Speak today's date."""

    current_date = datetime.datetime.now().strftime("%d %B %Y")

    logger.info(f"Date requested: {current_date}")

    speak(f"Today is {current_date}")


def battery_status():
    """Speak the current battery percentage."""

    battery = psutil.sensors_battery()

    if battery:

        logger.info(f"Battery status: {battery.percent}%")

        speak(f"Battery is at {battery.percent} percent")

    else:

        logger.warning("Battery information unavailable")

        speak("Battery information is not available")


def system_control(command):
    """Handle system control commands."""

    try:

        if "shutdown computer" in command:

            logger.info("Shutdown requested")

            speak("Shutting down the computer")

            os.system("shutdown /s /t 5")

            return True

        elif "restart computer" in command:

            logger.info("Restart requested")

            speak("Restarting the computer")

            os.system("shutdown /r /t 5")

            return True

        elif "lock computer" in command:

            logger.info("Lock workstation requested")

            speak("Locking the computer")

            ctypes.windll.user32.LockWorkStation()

            return True

        elif "sleep computer" in command:

            logger.info("Sleep requested")

            speak("Putting the computer to sleep")

            os.system(
                "rundll32.exe powrprof.dll,SetSuspendState 0,1,0"
            )

            return True

        elif "cancel shutdown" in command:

            logger.info("Shutdown cancelled")

            speak("Shutdown cancelled")

            os.system("shutdown /a")

            return True

    except Exception:

        logger.exception("System control error")

        speak("I couldn't complete the requested system operation.")

        return True

    return False