import pyttsx3

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        import speech_recognition as sr

        recognizer = sr.Recognizer()

        with sr.Microphone() as source:
            print("Boss, main sun raha hoon...")
            audio = recognizer.listen(source)

        command = recognizer.recognize_google(
            audio, language="hi-IN"
        )

        return command

    except Exception as error:
        print("Voice error:", error)
        return ""
