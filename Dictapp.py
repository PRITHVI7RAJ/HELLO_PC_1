import os 
import pyautogui
import webbrowser
import pyttsx3
from time import sleep

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 200)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

dictapp = {
    "commandprompt": "cmd",
    "paint": "paint",
    "word": "winword",
    "excel": "excel",
    "chrome": "chrome",
    "vscode": "code",
    "powerpoint": "powerpnt"
}

def openappweb(query):
    query = query.lower()
    speak("Launching, sir")

    if any(domain in query for domain in (".com", ".co.in", ".org")):
        query = query.replace("open", "")
        query = query.replace("jarvis", "")
        query = query.replace("launch", "")
        query = query.replace(" ", "")
        webbrowser.open(f"https://www.{query}")
        return

    for app, command in dictapp.items():
        if app in query:
            os.system(f"start {command}")
            return

def closeappweb(query):
    query = query.lower()
    speak("Closing, sir")

    if "tab" in query:
        count = 1
        if "5 tab" in query:
            count = 5
        elif "4 tab" in query:
            count = 4
        elif "3 tab" in query:
            count = 3
        elif "2 tab" in query:
            count = 2
        elif "one tab" in query or "1 tab" in query:
            count = 1

        for _ in range(count):
            pyautogui.hotkey("ctrl", "w")
            sleep(0.5)
        speak("All tabs closed")
        return

    for app, command in dictapp.items():
        if app in query:
            os.system(f"taskkill /f /im {command}.exe")
            return
