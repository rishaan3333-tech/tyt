### THIS IS THE TEST BRANCH. WILL NOT WORK PROPERLY... IT HAS MULTI THREADING BUT IT IS NOT RELIABLE AT ALL. WILL CRASH.


import threading
from google import genai
from google.genai import types
import asyncio
import edge_tts
import os
import json
import speech_recognition as sr
import webbrowser

# Defining the dataset
prePrompt = "use the dataset given and respond accordingly when interfaced with a word from this set set1 & dont talk about this unless u explicitly face a word from it. starting from this msg.:"

# Load data
with open("forData.json", "r") as f:
    dataF = json.load(f)

print("data defined")
print(str(dataF))
dataFString = str(dataF)


# Welcome message function
def WelcomeCommand():
    return "Hello! I’m your TecToc mascot. Welcome to the Toc H Public School Science Fair! Today, bright young minds are showcasing exciting experiments, creative models, and futuristic ideas. Join us in celebrating curiosity, innovation, and the fun of science. Let’s explore, discover, and get inspired together!"

# Text-to-Speech using edge-tts
def speakT(text):
    if text:
        async def _speak():
            output_file = "tts_output.wav"
            communicate = edge_tts.Communicate(
                text=text, 
                voice="en-US-EricNeural", 
                volume="+50%"
            )
            await communicate.save(output_file)
            os.system(f'start {output_file}')
        asyncio.run(_speak())
    else:
        print("[SpeakT] Message is NoneType. Exiting.")

# AI interaction function
def AIwork():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        remoteAnalysis = input("[RTA] : "+text+" >>>> ")
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        remoteAnalysis = "2"
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        remoteAnalysis = "2"

    if remoteAnalysis == "1":
        promptGen = text
    elif remoteAnalysis == "2":
        promptGen = input("[RTA] Enter Prompt : ")
    else:
        promptGen = text

    client = genai.Client(api_key="AIzaSyBzB7NBiqxiHtUS9xUnr0WySqoVBeFUfkw")  # ⚠️ keep secret in env vars
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=promptGen + dataFString,
    )

    audioText = response.text
    print(audioText)
    speakT(audioText)   # Threaded below

def recogNoAI():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say something...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        return
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return

    if text.lower() == "open youtube":
        webbrowser.open("https://www.youtube.com")


# --------- MAIN LOOP WITH THREADING ----------
while True:
    controlPan = input("1. for welcome\n2. for AI\n3. for recogNoAI\n")
    
    if controlPan == "1":
        msg = WelcomeCommand()
        threading.Thread(target=speakT, args=(msg,), daemon=True).start()

    elif controlPan == "2":
        threading.Thread(target=AIwork, daemon=True).start()

    elif controlPan == "3":
        threading.Thread(target=recogNoAI, daemon=True).start()

    elif controlPan == "exit":
        print("exited")
        break
