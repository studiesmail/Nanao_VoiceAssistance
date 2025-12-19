import cv2
import os
import numpy as np

DATASET_PATH = "dataset"
MODEL_FILE = "face_model.yml"

# Load face recognizer
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

print("Training started...")

for file in os.listdir(DATASET_PATH):
    if file.endswith(".jpg"):
        img_path = os.path.join(DATASET_PATH, file)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        if img is None:
            continue

        faces.append(img)
        labels.append(1)  # Single user = label 1

# Check if faces exist
if len(faces) == 0:
    print("ERROR: No face images found in dataset folder")
    exit()

# Train and save model
recognizer.train(faces, np.array(labels))
recognizer.save(MODEL_FILE)

print("Face training completed successfully")
print("Saved as face_model.yml")
