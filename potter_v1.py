import pyttsx3
import speech_recognition as sr
import os
import webbrowser
import datetime
import psutil
import pyautogui
import ctypes
import cv2
import threading


ASSISTANT_NAME = "potter"
REPEAT_MESSAGE = "Pardon me, could you repeat that?"

# Text-to-Speech Engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)  # David
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Potter:", text)
    engine.say(text)
    engine.runAndWait()

# Apps
apps = {
    "chrome": "chrome",
    "notepad": "notepad",
    "calculator": "calc",
    "vs code": "code",
    "paint": "mspaint",
    "spotify": "spotify",
}

camera_running = False
camera_thread = None

folders = {
    "downloads": os.path.join(os.path.expanduser("~"), "Downloads"),
    "documents": os.path.join(os.path.expanduser("~"), "Documents"),
    "desktop": os.path.join(os.path.expanduser("~"), "Desktop"),
}

# Websites
websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "whatsapp": "https://web.whatsapp.com"
}

def open_app(command):
    for app in apps:
        if app in command:
            speak(f"Opening {app}")
            os.system(f"start {apps[app]}")
            return True
    return False

def open_any_app(command):

    if command.startswith("open "):

        app_name = command.replace("open ", "").strip()

        try:
            speak(f"Opening {app_name}")
            os.system(f"start {app_name}")
            return True

        except:
            speak("Could not open application")

    return False

# folder opening function
def open_folder(command):
    for folder in folders:
        if folder in command:
            speak(f"Opening {folder}")
            os.startfile(folders[folder])
            return True
    return False

def open_website(command):
    for site in websites:
        if site in command:
            speak(f"Opening {site}")
            webbrowser.open(websites[site])
            return True
    return False

def google_search(command):
    if "search" in command:
        query = command.replace("search", "").strip()

        if query:
            speak(f"Searching for {query}")
            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )
            return True

    return False

def tell_time():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}")

def tell_date():
    current_date = datetime.datetime.now().strftime("%d %B %Y")
    speak(f"Today is {current_date}")

def battery_status():
    battery = psutil.sensors_battery()

    if battery:
        percent = battery.percent
        speak(f"Battery is at {percent} percent")
    else:
        speak("Battery information is not available")

# Volume control function
def volume_control(command):

    if "volume up" in command:
        for _ in range(5):
            pyautogui.press("volumeup")
        speak("Volume increased")
        return True

    elif "volume down" in command:
        for _ in range(5):
            pyautogui.press("volumedown")
        speak("Volume decreased")
        return True

    elif "mute" in command:
        pyautogui.press("volumemute")
        speak("Volume muted")
        return True

    elif "unmute" in command:
        pyautogui.press("volumemute")
        speak("Volume unmuted")
        return True

    return False

# System control function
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

# Screenshot function
def take_screenshot(command):

    if "take screenshot" in command:

        folder = os.path.join(os.getcwd(), "Screenshots")

        if not os.path.exists(folder):
            os.makedirs(folder)

        filename = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".png"

        filepath = os.path.join(folder, filename)

        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)

        speak("Screenshot saved successfully")

        return True

    return False
# run camera function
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

# Camera control function
def camera_control(command):

    global camera_running
    global camera_thread

    if "turn on camera" in command:

        if camera_running:
            speak("Camera is already running")
            return True

        speak("Opening camera")

        camera_running = True

        camera_thread = threading.Thread(target=run_camera)
        camera_thread.daemon = True
        camera_thread.start()

        return True

    elif "turn off camera" in command:

        if not camera_running:
            speak("Camera is already off")
            return True

        speak("Closing camera")

        camera_running = False

        return True

    return False

# Startup Greeting
speak(f"Hello Yuvraj. I am {ASSISTANT_NAME}.")

r = sr.Recognizer()
r.pause_threshold = 0.8
r.energy_threshold = 300

with sr.Microphone() as source:
    print("Calibrating microphone...")
    r.adjust_for_ambient_noise(source, duration=1)

while True:

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.2)
        print("Listening...")

        try:
            audio = r.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        except sr.WaitTimeoutError:
            continue

    try:
        command = r.recognize_google(audio).lower()

        print("You said:", command)

        if "exit" in command:

            camera_running = False

            if camera_thread and camera_thread.is_alive():
                camera_thread.join(timeout=2)

            speak("Goodbye Yuvraj")
            break

        elif open_app(command):
            pass

        elif open_folder(command):
            pass

        elif open_website(command):
            pass

        elif google_search(command):
            pass

        elif "time" in command:
            tell_time()

        elif "date" in command:
            tell_date()

        elif "battery" in command:
            battery_status()

        elif volume_control(command):
            pass

        elif system_control(command):
            pass

        elif take_screenshot(command):
            pass

        elif camera_control(command):
            pass

        elif open_any_app(command):
            pass

        else:
            speak(REPEAT_MESSAGE)

    except sr.UnknownValueError:
        print("Could not understand audio")

    except Exception as e:
        print("ERROR:", e)