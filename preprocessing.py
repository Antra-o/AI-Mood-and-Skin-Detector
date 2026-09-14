import os
import cv2
import numpy as np

# Path of dataset folder
dataset_path = "C:/Users/Dell/OneDrive/Desktop/pbl DL/Processed_Dataset-20260326T153319Z-1-001.zip"

# Emotion labels
emotions = ["happy", "sad", "angry", "neutral"]

# Lists to store images and labels
X = []
y = []

for label, emotion in enumerate(emotions):

    folder_path = os.path.join(dataset_path, emotion)

    if not os.path.exists(folder_path):
        print("Folder not found:", folder_path)
        continue

    for img_name in os.listdir(folder_path):

        img_path = os.path.join(folder_path, img_name)

        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

        if img is None:
            continue

        img = cv2.resize(img, (48, 48))
        img = img / 255.0

        X.append(img)
        y.append(label)

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

# Reshape for CNN
X = X.reshape(-1, 48, 48, 1)

print("Preprocessing completed successfully")
print("Total images loaded:", len(X))