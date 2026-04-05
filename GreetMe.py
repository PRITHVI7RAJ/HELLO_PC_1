import pyttsx3
from datetime import datetime


engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 200)

def speak(audio):   # ✅ ADD THIS
    engine.say(audio)
    engine.runAndWait()

def greetMe():
    hour = datetime.now().hour

    if hour >= 0 and hour <= 12:
        greet = "Good Morning"
    elif hour > 12 and hour <= 18:
        greet = "Good Afternoon"
    else:
        greet = "Good Evening"

    speak(f"{greet}, sir. Please tell me how can I help you")