import speech_recognition as sr

import pyttsx3


# =====================================
# TEXT TO SPEECH
# =====================================

engine = pyttsx3.init()


def speak(text):

    engine.say(text)

    engine.runAndWait()


# =====================================
# LISTEN FOR COMMAND
# =====================================

def listen_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(
            source
        )

        audio = recognizer.listen(
            source
        )

    try:

        command = recognizer.recognize_google(
            audio
        )

        print("You said:", command)

        return command.lower()

    except:

        return ""