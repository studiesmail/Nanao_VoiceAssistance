# Nanao Voice Assistance

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Nanao Voice Assistance is a Python-based voice assistant that integrates **face recognition** to personalize and secure user interaction. The assistant listens to voice commands and performs actions accordingly, while the face recognition scripts enable user identification.

---

## Features

- 🎤 **Voice Assistant Core**: Listens to and processes voice commands.  
- 👤 **Face Recognition Integration**: Capture and train face models to recognize users.  
- 🧩 **Modular Design**: Separate scripts for training, capturing, and running the assistant.

---

## Repository Structure
Nanao_VoiceAssistance/
* ├── model/ # Directory for trained models and related data
* ├── assistant.py # Main voice assistant program
* ├── face_capture.py # Capture face images from camera
* ├── face_train.py # Train face recognition model
* ├── face_model.yml # Saved face recognition model file
* ├── LICENSE # MIT License
* └── README.md # Project documentation


---

## Getting Started

### Requirements

- Python 3.x  
- OpenCV (`opencv-python`)  
- Speech recognition libraries (`speech_recognition`, `pyttsx3`)  
- Microphone and camera for input  

Install required packages using:

```bash
pip install opencv-python opencv-contrib-python pyttsx3 SpeechRecognition
```
# Installation

Clone the repository:
```
git clone https://github.com/studiesmail/Nanao_VoiceAssistance.git
cd Nanao_VoiceAssistance
```

# Install dependencies as listed above.

Usage
1. Capturing Faces

Run the face capture script to collect face images:
```
python face_capture.py
```

Follow the prompts to capture images for training.

2. Training the Face Recognition Model

After capturing images, train the face model:
```
python face_train.py
```

This will generate face_model.yml in the model/ directory.

3. Running the Assistant

Run the main assistant script:
```
python assistant.py
```

The assistant will activate and respond to voice commands. Recognized users can trigger personalized interactions.

# Example Voice Commands

- "What time is it?"

- "Open [application name]"

- "Search for [query] online"

- "Play music"

(Customize commands according to your assistant.py implementation.)

# Contributing

Contributions are welcome! Open an issue or submit a pull request for bug fixes, new features, or improvements.

# License

This project is licensed under the MIT License — see the LICENSE
 file for details.


---


