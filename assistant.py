import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Take voice command
def take_command():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
        
    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio)
        print("You said:", command)
    except:
        speak("Sorry, I didn't understand.")
        return ""
    
    return command.lower()

# Main assistant logic
def run_assistant():
    command = take_command()
    
    # if "time" in command:
    #     time = datetime.datetime.now().strftime("%H:%M")
    #     speak("The time is " + time)
        
    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")
        print(f"The time is {time}")


    elif "time" in command:
        now = datetime.datetime.now()
        hour = now.strftime("%I")
        minute = now.strftime("%M")
        am_pm = now.strftime("%p")

        speak(f"The time is {hour} {minute} {am_pm}")
        print(f"Time: {hour}:{minute} {am_pm}")

    elif "wikipedia" in command:
        speak("Searching Wikipedia...")
        topic = command.replace("wikipedia", "")
        result = wikipedia.summary(topic, sentences=2)
        speak(result)
        
    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
        
    elif "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")
        
    elif "play" in command:
        song = command.replace("play", "")
        pywhatkit.playonyt(song)
        speak("Playing " + song)
        
    elif "exit" in command:
        speak("Goodbye")
        exit()
        
    else:
        speak("I don't understand that command")

# Run assistant
if __name__ == "__main__":
    speak("Hello Divya, I am your voice assistant")
    
    while True:
        run_assistant()