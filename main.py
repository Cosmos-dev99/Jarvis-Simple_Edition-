import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
from web_name import websites
from App import App_path

engine = pyttsx3.init()

def speak(reply):
    engine.say(reply)
    engine.runAndWait()
recognizer = sr.Recognizer()
while True:
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source)
        temp_command = recognizer.recognize_google(audio)
        command = temp_command.lower()
        if "stop this program" in command:
            speak("Stopping the Program, Goodbye sir.")
            break
        if "jarvis" in command:
            speak("Hello Sir, how can i help you.")
            while True:
                try:
                    now = datetime.datetime.now()
                    print("Listening...")

                    with sr.Microphone() as source:
                        audio = recognizer.listen(source)

                    print("Recognizinig...")
                    temp_text = recognizer.recognize_google(audio)
                    text = temp_text.lower()
                    print(temp_text)

                    if "bye-bye" in text or "byebye" in text or "bye bye" in text or "bye" in text:
                        speak("Goodbye Sir, See you soon")
                        print("Goodbye!")
                        break
                    elif "how" in text:
                        speak("I'm fine sir.")
                        print("I'm Fine Sir.")

                    elif "hello" in text:
                        speak("Hello Sir")
                        print("Hello Sir")

                    elif "date" in text:
                        speak(now.strftime("%d %B %Y"))
                        print(now.strftime("%d %B, %Y"))

                    elif "day" in text:
                        speak(now.strftime("Today is %A"))
                        print(now.strftime("Today is %A"))


                    elif "time" in text:
                        speak(f"{int(now.strftime("%I"))} {int(now.strftime("%M"))} {now.strftime("%p")}")
                        print(f"{now.strftime("%I")}:{now.strftime("%M")} {now.strftime("%p")}")

                    elif "jarvis" in text:
                        speak("Yes Sir, I'm listening")
                        print("Yes sir.")
                        print("I'm listening")

                    # Opening app/website
                    for item in App_path:
                        if item in text:
                            os.startfile(App_path[item])
                            speak(f"Opening {item}")

                    for item in websites:
                        if item in text:
                            webbrowser.open(websites[item])
                            speak(f"Opening {item}")

                except sr.UnknownValueError:
                    print("Say Again...")
                    speak("I couldn't understand what you said")
                    speak("Please repeat what you just said")
                except Exception as e:
                    speak("Something went wrong.")
                    print(e)
    except:
        pass