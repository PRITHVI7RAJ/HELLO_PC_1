import pyttsx3
import speech_recognition as sr
import random

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source, 0, 4)

    try:
        print("Recognizing..")
        query = r.recognize_google(audio, language='en-in')
        print(f"You Said : {query}\n")
        return query
    except Exception:
        print("Say that again")
        return ""

def game_play():
    speak("Let's play Rock Paper Scissors!")
    print("LET'S PLAY!")

    me_score = 0
    com_score = 0
    choices = ("rock", "paper", "scissors")
    rounds = 0

    while rounds < 5:
        com_choose = random.choice(choices)
        query = takeCommand().lower().strip()

        if query not in choices:
            speak("Please say rock, paper, or scissors.")
            continue

        print(f"Computer chose: {com_choose}")

        if query == com_choose:
            speak("It's a tie.")
        elif (query == "rock" and com_choose == "scissors") or \
             (query == "paper" and com_choose == "rock") or \
             (query == "scissors" and com_choose == "paper"):
            speak("You win this round.")
            me_score += 1
        else:
            speak("Computer wins this round.")
            com_score += 1

        print(f"Score:- ME :- {me_score} : COM :- {com_score}")
        rounds += 1

    print(f"FINAL SCORE :- ME :- {me_score} : COM :- {com_score}")
    if me_score > com_score:
        speak("You won the game! Well done.")
    elif me_score < com_score:
        speak("I won the game!")
    else:
        speak("The game is a tie.")
    