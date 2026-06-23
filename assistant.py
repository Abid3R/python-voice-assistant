import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes
import requests

engine = pyttsx3.init()

def speak(text):
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio)
        print(f"You said: {query}")
        return query.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

def get_weather(city):
    url = f"https://wttr.in/{city}?format=3"
    response = requests.get(url)
    return response.text

def run():
    speak("Hello! I am your voice assistant. How can I help you?")
    while True:
        query = listen()
        if not query:
            continue
        if "time" in query:
            time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {time}")
        elif "date" in query:
            date = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {date}")
        elif "wikipedia" in query:
            query = query.replace("wikipedia", "").strip()
            speak("Searching Wikipedia")
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        elif "open youtube" in query:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")
        elif "open google" in query:
            webbrowser.open("https://google.com")
            speak("Opening Google")
        elif "joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)
        elif "weather" in query:
            speak("Which city?")
            city = listen()
            if city:
                weather = get_weather(city)
                speak(weather)
        elif "open spotify" in query:
            import os
            os.startfile(r"C:\Users\USER\AppData\Roaming\Spotify\Spotify.exe")
            speak("Opening Spotify")
        elif "open riot" in query:
            import os
            os.startfile(r"D:\Games\valorant\Riot Games\Riot Client\RiotClientServices.exe")
            speak("Opening Riot Client")
        elif "open chrome" in query:
            import os
            os.startfile(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
            speak("Opening Chrome")
        elif "goodbye" in query or "exit" in query or "quit" in query:
            speak("Goodbye! Have a great day!")
            break

if __name__ == "__main__":
    run()