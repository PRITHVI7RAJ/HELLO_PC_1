import pywhatkit
import pyttsx3
import datetime
import speech_recognition
from datetime import timedelta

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

strTime = int(datetime.datetime.now().strftime("%H"))
update = int((datetime.datetime.now() + timedelta(minutes=2)).strftime("%M"))

def sendMessage():
    speak("Who do you want to message")
    try:
        a = int(input("Person 1 - 1\nPerson 2 - 2\n"))
        if a == 1:
            speak("What's the message")
            message = input("Enter the message: ").strip()
            if message:
                pywhatkit.sendwhatmsg("+917808871089", message, time_hour=strTime, time_min=update)
                speak("Message sent")
            else:
                speak("No message entered")
        elif a == 2:
            speak("Person 2 not implemented yet")
        else:
            speak("Invalid choice")
    except ValueError:
        speak("Invalid input")
    except Exception as e:
        speak("Error sending message")
        print(f"Error: {e}")