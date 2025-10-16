from google import genai
from google.genai import types
import asyncio
import edge_tts
import os
import json
import speech_recognition as sr
import webbrowser
import random

# data loads from forData.json

qList = ["First Question! Do you know which planet is called the red planet",
         "On the space station we float due to micro gravity can anyone tell me what is the weight of an astronaut in space ?",
         "Which Travels Faster - sound or light"]

anList = ["Correct! Hey You Guys are pretty smart.","Excellent you are future scientists.","Correct! You guys are amazing!"]

dataF = {}

with open("forData.json", "r") as f:
    loaded_data = json.load(f)

dataF = loaded_data

print("data defined")
print(str(dataF))

dataFString = str(dataF)

## data conversion ends

# Welcome message function
def WelcomeCommand():
    global welcomeCmd
    print("welcome cmd (1)")
    welcomeCmd = "Hello! I’m Talkie, your TecToc mascot. Welcome to the Toc H Public School Science Fair! Today, bright young minds are showcasing exciting experiments, creative models, and futuristic ideas. Join us in celebrating curiosity, innovation, and the fun of science. Let’s explore, discover, and get inspired together!"

# Text-to-Speech using edge-tts
def speakT(text):
    if text:
        try:
            async def _speak():
                output_file = "tts_output.aiff"
                communicate = edge_tts.Communicate(text=text, voice="en-US-GuyNeural",rate="-5%", volume="+50%")
                await communicate.save(output_file)

                # Use Windows default player to play the file
                os.system(f'start {output_file}')

            asyncio.run(_speak())
        except Exception as e:
            print("TTS Error:", str(e))
    else:
        print("[SpeakT] Message is NoneType. Exiting.")

# AI function
def AIwork():
    global promptGen, audioText, client

    # Initialize recognizer
    recognizer = sr.Recognizer()

    # Use the microphone as the source
    with sr.Microphone() as source:
        print("Say something...")
        recognizer.adjust_for_ambient_noise(source)  # Reduce background noise
        audio = recognizer.listen(source)

    try:
        # Recognize speech using Google Web Speech API
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        remoteAnalysis = input("[RTA] : "+text+" >>>> ")

    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        remoteAnalysis = "2"
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        remoteAnalysis = "2"
    except KeyboardInterrupt:
        print("key inter")
        remoteAnalysis = "2"


    if remoteAnalysis == "1":
        promptGen = text
    elif remoteAnalysis == "2":
        promptGen = input("[RTA] Enter Prompt : ")
    elif remoteAnalysis == "exit":
        print("exit0")
        exit()
    else:
        promptGen = text

    client = genai.Client(api_key="AIzaSyBzB7NBiqxiHtUS9xUnr0WySqoVBeFUfkw")  # Replace with env var if needed

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=promptGen + dataFString,
    )

    audioText = response.text
    print(response.text)

def thinkingState():
    print("Talkie is Thinking....")
    os.system(f'start {"think.wav"}')

def recogNoAI():
    recognizer = sr.Recognizer()

    # Use the microphone as the source
    with sr.Microphone() as source:
        print("Say something...")
        recognizer.adjust_for_ambient_noise(source)  # Reduce background noise
        audio = recognizer.listen(source)

    try:
        # Recognize speech using Google Web Speech API
        text = recognizer.recognize_google(audio)
        print("You said:", text)

    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")

    promptGen = text

    if promptGen.lower() == "open youtube":
        webbrowser.open("https://www.youtube.com")
    elif promptGen.lower() == "play a song":
        webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    elif promptGen.lower() == "open files":
        os.system("start explorer")


def remoteFunction(x):
    print(x)

def questionMode():
    print("[QMO] \033[92mQuestion Mode Entered.\033[00m")

def safeMode():
    global promptGen, audioText, client

    # Take text input instead of speech recognition
    promptGen = input("[Text Mode] Enter your query >>> ")

    if promptGen.lower() == "exit":
        print("exit0")
        exit()

    # Initialize client
    client = genai.Client(api_key="AIzaSyBzB7NBiqxiHtUS9xUnr0WySqoVBeFUfkw")  # Replace with env var if needed

    # Generate response
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=promptGen + dataFString,
    )

    audioText = response.text
    print(audioText)
    speakT(audioText)

# Main loop
while True:
    controlPan = input("1. for welcome\n2. for AI\n3. Safe Mode\n4. QMO Mode\n")
    if controlPan == "1":
        WelcomeCommand()
        speakT(welcomeCmd)

    elif controlPan == "2":
        AIwork()
        #thinkingState()
        speakT(audioText)

    elif controlPan == "3":
        print("safeMode handled (0)")
        safeMode()
    
    elif controlPan == "4":
        questionMode()
        qInput = int(input("[QMO] enter question index >>>> "))
        try:
            speakT(qList[qInput])
        except IndexError:
            print("[QMO] question index out of range, proceeding to ask random question")
            speakT(qList[random.choice(range(0,len(qList)))])
        aInput = input("[QMO] 1 for done >>> ")
        if aInput == "1":
            print("[speakT] start acknowledge")
            speakT(anList[random.choice(range(0,len(anList)))])
        else:
            print("NoneType, going back to controlPan.")
        
    elif controlPan == "GMS":
        speakT("Good Morning Dr. Soupriya Ma'am") # supriya mam, cs varghese sir, kurian sir, preethi mam, tessy mam
    elif controlPan == "GMM":
        speakT("Good Morning Madhu Cherian Sir")
    elif controlPan == "GMJ":
        speakT("Good Morning N.J. Johnson Sir")
    elif controlPan == "GMC":
        speakT("Good Morning Engineer C.S. Varghese Sir")
    elif controlPan == "GMK":
        speakT("Good Morning Kyurian Thomas Sir")
    elif controlPan == "GMP":
        speakT("Good Morning Dr. Preethi Ma'am")
    elif controlPan == "GMT":
        speakT("Good Morning Tessy Ma'am")
    elif controlPan == "GM":
        speakT("Good Morning")
    elif controlPan == "GREET":
        speakT("warm Greetings to all the vibrant young scientists out there")
    elif controlPan == "EXITS":
        speakT("You guys are truly amazing. your curiosity is brighter than stars, keep exploring! keep inventing! and one day i will welcome you on the space station as my fellow astronauts, it is time for me to return to space, goodbye and good luck!! Love you all at Toc-H")
        

    elif controlPan == "MAINS":
        speakT("I have just landed from the space station, I heard that Toc - H is the launchpad of brilliant ideas. May I test how smart you are ?")
    elif controlPan == "QUIZ":
        speakT("Now it is the time for quizzing me, You may ask any question to me")

    elif controlPan == "PTM":
        speakT("It's a pleasure to meet you")

    elif controlPan == "exit":
        print("exited")
        #speakT("Hmmm.. Talkie is thinking about your query...") 
        exit()