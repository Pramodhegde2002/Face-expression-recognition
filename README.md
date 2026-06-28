# Facial Expression Recognition using Deep Learning

## Overview
This project detects human facial emotions from images and live webcam feed using Deep Learning, TensorFlow, Keras, and OpenCV.

## Features
- Real-time emotion detection using webcam
- Emotion detection from uploaded images
- GUI launcher using Tkinter
- Face detection using Haar Cascade Classifier
- CNN model trained on facial expression dataset

## Technologies Used
- Python
- TensorFlow
- Keras
- OpenCV
- NumPy
- Tkinter

## Project Structure
```
facial_emotion/
│
├── launcher.py
├── main.py
├── test.py
├── testdata.py
├── model_file_30epochs.h5
├── haarcascade_frontalface_default.xml
├── background.png
└── requirements.txt
```

## Emotions Detected
- Angry
- Disgust
- Fear
- Happy
- Neutral
- Sad
- Surprise

## Run Project

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run live emotion detection
```bash
python test.py
```

### Run image emotion detection
```bash
python testdata.py
```

## Author
Pramod Hegde
