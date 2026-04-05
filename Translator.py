from googletrans import Translator
from gtts import gTTS
import pyttsx3
import speech_recognition
import os
from playsound import playsound
import time

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)

    try:
        print("Understanding..")
        query = r.recognize_google(audio, language='en-in')
        print(f"You Said: {query}\n")
        return query
    except Exception:
        print("Say that again")
        return ""

def translategl(query):
    speak("Sure sir")
    translator = Translator()
    speak("Choose the language in which you want to translate")
    dest_lang = input("To_Lang :- ").strip()

    try:
        text_to_translate = translator.translate(query, src="auto", dest=dest_lang)
        text = text_to_translate.text
        print(f"Translated text: {text}")

        speakgl = gTTS(text=text, lang=dest_lang, slow=False)
        speakgl.save("voice.mp3")
        playsound("voice.mp3")

        time.sleep(5)
        os.remove("voice.mp3")
    except Exception as e:
        print(f"Unable to translate: {e}")
        speak("Unable to translate")