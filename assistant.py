import pyttsx3
import datetime
import os
import json
import pyaudio
import random
import cv2
import numpy as np
from vosk import Model, KaldiRecognizer

# ================== CONFIG ==================
WAKE_WORD = "nanao"
MODEL_PATH = "model"
NOTES_FILE = "notes.txt"
FACE_MODEL = "face_model.yml"

# ================== TEXT TO SPEECH ==================
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ================== FACE UNLOCK ==================
def face_unlock():
    cam = cv2.VideoCapture(0)
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read(FACE_MODEL)

    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    speak("Please look at the camera")

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            _, confidence = recognizer.predict(gray[y:y+h, x:x+w])

            if confidence < 60:
                cam.release()
                cv2.destroyAllWindows()
                return True

        cv2.imshow("Face Unlock", frame)
        if cv2.waitKey(1) == 27:  # ESC key
            break

    cam.release()
    cv2.destroyAllWindows()
    return False

# ================== SPEECH RECOGNITION ==================
model = Model(MODEL_PATH)

p = pyaudio.PyAudio()
stream = p.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=16000,
    input=True,
    frames_per_buffer=4000
)
stream.start_stream()

def listen_once():
    recognizer = KaldiRecognizer(model, 16000)
    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            return result.get("text", "").lower()

# ================== CALCULATOR ==================
def calculate(command):
    exp = command.replace("calculate", "").strip()

    exp = exp.replace("plus", "+") \
             .replace("minus", "-") \
             .replace("times", "*") \
             .replace("multiplied by", "*") \
             .replace("divided by", "/")

    try:
        result = eval(exp)
        speak(f"The answer is {result}")
    except:
        speak("Sorry, I could not calculate that")

# ================== COMMAND PROCESS ==================
def process(command):

    if "time" in command:
        speak(datetime.datetime.now().strftime("The time is %I:%M %p"))

    elif "date" in command:
        speak(datetime.datetime.now().strftime("Today is %B %d %Y"))

    elif "open notepad" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "open calculator" in command:
        os.system("calc")
        speak("Opening Calculator")

    elif "your name" in command:
        speak("I am your offline assistant")

    elif "joke" in command:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs.",
            "Why did the computer get tired? Too many tabs open.",
            "Python programmers love exceptions. They always catch them."
        ]
        speak(random.choice(jokes))

    elif "calculate" in command:
        calculate(command)

    elif "write note" in command:
        note = command.replace("write note", "").strip()
        with open(NOTES_FILE, "a") as f:
            f.write(note + "\n")
        speak("Note saved")

    elif "read notes" in command:
        if not os.path.exists(NOTES_FILE):
            speak("You have no notes")
        else:
            with open(NOTES_FILE, "r") as f:
                notes = f.read()
            speak("Your notes are")
            speak(notes)

    elif "clear notes" in command:
        open(NOTES_FILE, "w").close()
        speak("All notes cleared")

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        exit()

    else:
        speak("I did not understand that command")

# ================== MAIN ==================
if not face_unlock():
    speak("Face not recognized. Access denied.")
    exit()

speak("Face recognized. Assistant unlocked.")
speak("Offline assistant ready")

while True:
    print("Waiting for wake word...")
    text = listen_once()
    print("Heard:", text)

    if WAKE_WORD in text:
        speak("Yes?")
        command = listen_once()
        print("Command:", command)
        process(command)
