import cv2 as cv
import numpy as np 
import os

people=['Ben Afflek', 'Elton John', 'Jerry Seinfield', 'Madonna', 'Mindy Kaling']

# Load Haar Cascade
haar_cascade=cv.CascadeClassifier(r'C:\Users\AHSAN\OneDrive\Desktop\Programming related\Python\OpenCv2\haar_face.xml')
if haar_cascade.empty():
    print("Error: Could not load Haar Cascade classifier")
    exit()

# Load features and labels
try:
    features=np.load('features.npy', allow_pickle=True)
    labels=np.load('labels.npy', allow_pickle=True)
    print(f"Features and labels loaded successfully")
except FileNotFoundError as e:
    print(f"Error: Could not load features or labels - {e}")
    exit()

# Create and load face recognizer
face_recognizer=cv.face.LBPHFaceRecognizer_create()
try:
    face_recognizer.read('face_trained.yml')
    print("Face recognizer model loaded successfully")
except Exception as e:
    print(f"Error: Could not load face recognizer model - {e}")
    exit()

# Correct image path (use only one path)
img_path=r'C:\Users\AHSAN\OneDrive\Desktop\Programming related\Python\OpenCv2\val\madonna\3.jpg'

# Check if image path exists
if not os.path.exists(img_path):
    print(f"Error: Image file not found at {img_path}")
    exit()

# Load image
img=cv.imread(img_path)
if img is None:
    print(f"Error: Could not read image from {img_path}")
    exit()

gray=cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('person', gray)

face_rect=haar_cascade.detectMultiScale(gray, 1.1, 4)

if len(face_rect) == 0:
    print("Warning: No faces detected in the image")
else:
    for (x, y, w, h) in face_rect:
        face_roi=gray[y:y+h, x:x+w]

        label, confidence=face_recognizer.predict(face_roi)
        print(f'Label={label} ({people[label]}) with a confidence of {confidence}')

        cv.putText(img, people[label], (x, y), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), thickness=2)

cv.imshow('Detected face', img)
cv.waitKey(0)
cv.destroyAllWindows() 