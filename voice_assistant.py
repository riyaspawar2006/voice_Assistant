import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize voice engine
engine = pyttsx3.init()

# Function to speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Function to listen
def take_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        print("Recognizing...")

        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower()

    except:

        return ""

# Welcome message
speak("Hello! I am your Voice Assistant.")

# Main program
while True:

    command = take_command()

    if "hello" in command:

        speak("Hello! How can I help you?")

    elif "time" in command:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        speak("Current time is " + current_time)

    elif "date" in command:

        today = datetime.datetime.now().strftime("%d %B %Y")

        speak("Today's date is " + today)

    elif "search" in command:

        query = command.replace("search", "")

        speak("Searching Google")

        webbrowser.open("https://www.google.com/search?q=" + query)

    elif "open google" in command:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    elif "exit" in command or "bye" in command:

        speak("Goodbye!")

        break

    else:

        speak("Sorry, I don't understand.")