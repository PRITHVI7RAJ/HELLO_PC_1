import pyttsx3
import datetime
import os 
import time

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",200)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

with open("Alarmtext.txt","r") as extractedtime:
    alarm_text = extractedtime.read().strip()

with open("Alarmtext.txt","w") as deletetime:
    deletetime.truncate(0)

if not alarm_text:
    print("No alarm time found in Alarmtext.txt")
    exit()

def ring(alarm_text):
    timenow = alarm_text.replace("hello","")
    timenow = timenow.replace("set an alarm","")
    timenow = timenow.replace(" and ",":")
    Alarmtime = timenow.strip()
    print(Alarmtime)
    while True:
        currenttime = datetime.datetime.now().strftime("%H:%M:%S")
        if currenttime == Alarmtime:
            speak("Alarm ringing, sir")
            os.startfile("0.mp3")
            break
        time.sleep(1)

ring(alarm_text)