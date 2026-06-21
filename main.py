import sys
import time
import requests
import speech_recognition as sr
# The pyaudiowpatch library is a drop-in replacement for PyAudio that works on platforms where PyAudio may have issues, such as Windows. It provides the same interface as PyAudio, allowing you to use it without changing your existing code.
import pyaudiowpatch as pyaudio
sys.modules['pyaudio'] = pyaudio
import pyttsx3
from datetime import datetime
import os

engine = pyttsx3.init()

#engine.say(f"Good Morning! Please Wait While I calibrate your microphone. When you see the message box, Wait 3 seconds and then say '{wake_word}' to begin.")
#engine.runAndWait()

def perform_action(command):
    """Executes a simple action based on the voice command."""
    if "hello" in command or "greet" in command:
        print("Action Executed: Greeting user! Hello there!")
        engine.say("Good Morning! What's the plan for today?")
        engine.runAndWait()
    elif "time" in command:
        current_time = time.strftime("%H:%M")
        print(f"Action Executed: The current time is {current_time}.")
        engine.say(f"The current time is {current_time}.")
        engine.runAndWait()
    elif "status" in command:
        print("Action Executed: Checking system... Everything is running smoothly.")
        engine.say("Checking system... Everything is running smoothly.")
        engine.runAndWait()
    elif "weather" in command:
       # weather_report = get_weather() 
        print("Weather heard")
        engine.say("Collecting Weather Report")
        engine.runAndWait()
        weather_report = get_weather()
        engine.say(weather_report)
        engine.runAndWait
    elif "restart" in command:
        engine.say("Cleaning Up and Restarting System. Please wait.")
        engine.runAndWait()
        time.sleep(5)
        engine.say("Restarting system. Please wait.")
        engine.runAndWait()
        restart_script()
    elif "shutdown" in command:
        print("Acknowledged.")
        shutdown_script()
    else:
        print(f"Action Executed: Custom action triggered for '{command}'.")
        
def get_weather(city_name="Perth"):
    """Fetches text-based weather data from wttr.in endpoint"""
    try:
        # If city_name is empty, wttr.in automatically identifies your location by IP
        url = f"https://wttr.in/{city_name}?format=%C+and+%t"
        response = requests.get(url, timeout=5)
        weather_info = response.text.strip()
        
        if response.status_code == 200:
            return response.text.strip()
        else:
            return "Unable to reach the weather service right now."
    except Exception:
        return "I could not fetch the weather data due to a connection issue."

def listen_for_command(recognizer, source, prompt_text, timeout_duration=5):
    """Helper function to capture and convert voice to text."""
    print(prompt_text)
    try:
        # Listen for a short phrase
        audio = recognizer.listen(source, timeout=timeout_duration, phrase_time_limit=3)
        text = recognizer.recognize_google(audio).lower()
        print(f"Heard: '{text}'")
        return text
    except (sr.UnknownValueError, sr.WaitTimeoutError):
        return None
    except sr.RequestError as e:
        print(f"API Error: {e}")
        return None
    
def restart_script():
    """Restarts the script smoothly, safely handling folder spaces."""
    print("\nRestarting system...")
    
    # sys.argv[0] is the absolute path to your script (including spaces)
    script_path = sys.argv[0]
    
    # 1. Clean up the text-to-speech engine before exiting
    try:
        global engine
        engine.stop()
    except NameError:
        pass
        
    # 2. Use double quotes around the script path to secure spaces for Windows
    os.execv(sys.executable, ['python', f'"{script_path}"'] + sys.argv[1:])

def shutdown_script():
    """Shuts down the script gracefully."""
    print("\nShutting down system...")
    
    # 1. Clean up the text-to-speech engine before exiting
    try:
        global engine
        engine.stop()
    except NameError:
        pass
    print("\nEngine Stopped. Goodbye!\n")
    print("Stop Code: E01 - Refer to Manual for details.")
    sys.exit()

def main():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    wake_word = "activate"
    engine.say(f"Good Morning! Please Wait While I calibrate your microphone. When you see the message box, Wait 3 seconds and then say '{wake_word}' to begin.")
    engine.runAndWait()

    print("Calibrating microphone for background noise...")
    with microphone as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
    
    print(f"\nSystem ready. Say '{wake_word}' to begin.")

    while True:
        with microphone as source:
            # Step 1: Wait quietly for the wake word
            wake_text = listen_for_command(recognizer, source, "Listening for wake word...", timeout_duration=None)
            
            if wake_text and wake_word in wake_text:
                print(f"\nWake word '{wake_word}' detected!")
                
                # Show the list of simple actions on screen
                print("\n--- AVAILABLE ACTIONS ---")
                print("1. 'Hello' (Greets you)")
                print("2. 'Time'  (Tells the time)")
                print("3. 'Status'(Checks system)")
                print("4. 'Weather' (Checks weather)")
                print("5. 'Restart' (Restarts the script)")
                print("-------------------------\n")
                
                # Step 2: Immediately listen for the action choice
                action_text = listen_for_command(recognizer, source, "What action would you like to perform?", timeout_duration=7)
                
                if action_text:
                    perform_action(action_text)
                else:
                    print("No valid action heard. Going back to standby.")
                    engine.say("Standby Mode Activated.")
                    engine.runAndWait()
                
                print(f"\nReturning to standby. Say '{wake_word}' to try again.")
                time.sleep(2)

if __name__ == "__main__":
    
    main()
