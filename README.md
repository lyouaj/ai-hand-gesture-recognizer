# AI Hand Gesture Recognizer

A simple real-time Computer Vision project that detects a hand through a webcam, counts the number of raised fingers, and recognizes basic hand gestures.

## Features

- Real-time hand detection
- Finger counting from 0 to 5
- Thumbs Up → GOOD
- Thumbs Down → BAD
- MediaPipe hand landmarks visualization
- Real-time webcam processing

## Technologies

- Python 3.11
- OpenCV
- MediaPipe
- NumPy

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd hand-gesture-ai

2. Run the application
python main.py

3. Use your webcam

Show your hand in front of the camera.

The application will display:

The number of fingers detected
Hand landmarks
👍 GOOD for thumbs up
👎 BAD for thumbs down

Press Q to close the application.

How It Works

The webcam captures the image using OpenCV.

MediaPipe detects the hand and identifies 21 hand landmarks.

The program analyzes the position of these landmarks to:

Detect the hand
Count the fingers
Recognize basic gestures
Display the result in real time

Project Workflow

Webcam
   ↓
OpenCV
   ↓
Hand Detection
   ↓
MediaPipe
   ↓
21 Hand Landmarks
   ↓
Finger Position Analysis
   ↓
Finger Counting + Gesture Recognition
   ↓
Real-Time Result


## 📸 Demo

![AI Hand Gesture Recognizer](demo.png)

## 🔮 Future Improvements

- Add more hand gestures
- Improve gesture accuracy
- Improve left/right hand detection
- Add a graphical user interface
- Add gesture history
- Add more interactive features

## 👨‍💻 Author

**Ilyass Lyouaj**

Bachelor in Big Data & Artificial Intelligence