import datetime
import psutil
import os
import ctypes

from speech import speak


def tell_time():

    current_time = datetime.datetime.now().strftime("%I:%M %p")

    speak(f"The time is {current_time}")


def tell_date():

    current_date = datetime.datetime.now().strftime("%d %B %Y")

    speak(f"Today is {current_date}")


def battery_status():

    battery = psutil.sensors_battery()

    if battery:

        speak(f"Battery is at {battery.percent} percent")

    else:

        speak("Battery information is not available")


def system_control(command):

    if "shutdown computer" in command:

        speak("Shutting down the computer")

        os.system("shutdown /s /t 5")

        return True

    elif "restart computer" in command:

        speak("Restarting the computer")

        os.system("shutdown /r /t 5")

        return True

    elif "lock computer" in command:

        speak("Locking the computer")

        ctypes.windll.user32.LockWorkStation()

        return True

    elif "sleep computer" in command:

        speak("Putting the computer to sleep")

        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

        return True

    elif "cancel shutdown" in command:

        speak("Shutdown cancelled")

        os.system("shutdown /a")

        return True

    return False