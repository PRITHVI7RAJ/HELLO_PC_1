import requests
import json
import pyttsx3

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
rate = engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def latestnews():
    api_dict = {
        "business": "https://newsapi.org/v2/top-headlines?country=in&category=business&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc",
        "entertainment": "https://newsapi.org/v2/top-headlines?country=in&category=entertainment&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc",
        "health": "https://newsapi.org/v2/top-headlines?country=in&category=health&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc",
        "science": "https://newsapi.org/v2/top-headlines?country=in&category=science&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc",
        "sports": "https://newsapi.org/v2/top-headlines?country=in&category=sports&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc",
        "technology": "https://newsapi.org/v2/top-headlines?country=in&category=technology&apiKey=15f7e1b63ffc4c5997a6e159b2b875dc"
    }

    speak("Which field news do you want: business, health, technology, sports, entertainment, science")
    field = input("Type field news that you want: ").strip().lower()

    url = api_dict.get(field)
    if not url:
        speak("Sorry, I don't have news for that category.")
        return

    try:
        news = requests.get(url).json()
        speak("Here is the first news.")

        articles = news.get("articles", [])
        for article in articles:
            title = article.get("title", "No title")
            print(title)
            speak(title)
            news_url = article.get("url", "")
            if news_url:
                print(f"For more info visit: {news_url}")

            a = input("[press 1 to cont] and [press 2 to stop]: ")
            if a == "2":
                break

        speak("That's all")
    except Exception as e:
        speak("Sorry, I couldn't fetch the news.")
        print(f"Error: {e}")