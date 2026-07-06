import threading
import queue
import pyttsx3

engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

speech_queue = queue.Queue()


def speech_worker():
    while True:
        text = speech_queue.get()

        try:
            print(f"Potter: {text}")
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print("Speech Error:", e)

        speech_queue.task_done()


threading.Thread(
    target=speech_worker,
    daemon=True
).start()


def speak(text):
    speech_queue.put(text)