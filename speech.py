import pyttsx3
import speech_recognition as sr
import threading

# -----------------------------
# Text-to-Speech Engine
# -----------------------------
engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

speech_lock = threading.Lock()

# -----------------------------
# Speech Recognition
# -----------------------------
recognizer = sr.Recognizer()
recognizer.pause_threshold = 1.0
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True


def speak(text):
    """Blocking, thread-safe speech."""

    with speech_lock:
        print(f"Potter: {text}")
        engine.say(text)
        engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        print("Listening...")

        try:
            audio = recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=8
            )

            command = recognizer.recognize_google(audio).lower()

            print("You said:", command)

            return command

        except sr.WaitTimeoutError:
            print("Listening timed out.")
            return None

        except sr.UnknownValueError:
            print("Could not understand audio")
            return None

        except sr.RequestError as e:
            print("Speech Recognition Error:", e)
            return None

        except Exception as e:
            print("Error:", e)
            return None