import pyttsx3
import speech_recognition as sr


engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)


def speak(text):
    print(f"Potter: {text}")
    engine.say(text)
    engine.runAndWait()


recognizer = sr.Recognizer()
recognizer.pause_threshold = 0.8
recognizer.energy_threshold = 300


def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.2)
        print("Listening...")

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            command = recognizer.recognize_google(audio).lower()
            print("You said:", command)
            return command

        except sr.WaitTimeoutError:
            return None

        except sr.UnknownValueError:
            print("Could not understand audio")
            return None

        except Exception as e:
            print("Error:", e)
            return None