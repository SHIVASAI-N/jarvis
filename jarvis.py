import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser

# Initialize the recognizer and the text-to-speech engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

# Set the voice to a specific one (change index as needed)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Change index to the desired English voice

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for a command from the microphone."""
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio, language='en-US')  # English language code
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
            return ""
        except sr.RequestError:
            print("Could not request results from Google Speech Recognition service.")
            return ""

def respond_to_command(command):
    """Respond to recognized commands."""
    if 'hello friday' in command:
        speak("Hi sir what can i do for you?")
    if 'what your age' in command:
        speak("my current age is infinty.")
    if 'thank you' in command:
        speak("its my pleasure.")
    if 'i love you friday' in command:
        speak("love you two sir")
    elif 'time' in command:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The current time is {current_time}.")
    elif 'open youtube' in command:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
    elif 'open file explorer' in command:
        speak("Opening File Explorer.")
        open_file_explorer()
    elif 'open whatsapp' in command:
        speak("Opening WhatsApp.")
        open whatsapp()
    elif 'open chrome' in command:
        speak("Opening Google Chrome.")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")  # Update this path
    elif 'open pubg' in command:
        speak("Opening PUBG.")
        open_pubg()
    elif 'close youtube' in command:
        speak("Closing YouTube.")
        close_youtube()
    elif 'stop' in command:
        speak("Stopping the assistant. You can say 'continue' to resume.")
        return False  # Stop listening
    elif 'continue' in command:
        speak("Resuming the assistant.")
        return True  # Resume listening
    elif 'exit' in command or 'quit' in command:
        speak("bye!")
        return False
    else:
        speak("I'm sorry, I can't help with that.")
    return True

def open_file_explorer():
    """Open File Explorer based on the operating system."""
    if os.name == 'nt':  # For Windows
        os.startfile('explorer')
    elif os.name == 'posix':  # For macOS
        os.system('open .')  # For macOS
        # os.system('xdg-open .')  # Uncomment for Linux

def open_pubg():
    """Open PUBG application."""
    if os.name == 'nt':  # For Windows
        os.startfile("C:\\Program Files (x86)\\Steam\\steamapps\\common\\PUBG\\TslGame\\Binaries\\Win64\\TslGame.exe")  # Update this path
    # Add similar commands for macOS or Linux if applicable

def close_youtube():
    """Close the web browser (this will close all tabs)."""
    if os.name == 'nt':  # For Windows
        os.system("taskkill /im chrome.exe /f")  # Change 'chrome.exe' to your browser's executable if needed
    elif os.name == 'posix':  # For macOS
        os.system("pkill -f 'Google Chrome'")  # Change 'Google Chrome' to your browser's name if needed

def close_chrome():
    """Close Google Chrome."""
    if os.name == 'nt':  # For Windows
        os.system("taskkill /im chrome.exe /f")  # Change 'chrome.exe' to your browser's executable if needed
    elif os.name == 'posix':  # For macOS
        os.system("pkill -f 'Google Chrome'")  # Change 'Google Chrome' to your browser's name if needed

def close_pubg():
    """Close PUBG application."""
    if os.name == 'nt':  # For Windows
        os.system("taskkill /im TslGame.exe /f")  # Change 'TslGame.exe' if the executable name is different
    # Add similar commands for macOS or Linux if applicable


def main():
    """Main function to run the voice assistant."""
    speak("Hello! I am your voice assistant.")
    while True:
        command = listen()
        if not respond_to_command(command):
            break

def main():
    """Main function to run the voice assistant."""
    speak("Hello! I am your voice assistant.")
    is_running = True  # Flag to control the assistant's state
    while True:
        if is_running:
            command = listen()
            is_running = respond_to_command(command)
        else:
            # If the assistant is stopped, keep listening for the "continue" command
            command = listen()
            if 'continue' in command:
                is_running = True
                speak("Resuming the assistant.")

if __name__ == "__main__":
    main()