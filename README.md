# ✋ Hand Gesture Recognition

**An AI-powered real-time Hand Gesture Recognition system using Computer Vision and MediaPipe.**

Detect hands, track 21 hand landmarks, and count open fingers using a webcam.

## 🚀 Live Demo

### [👉 TRY MY HAND GESTURE RECOGNITION PROJECT](https://huggingface.co/spaces/Ravirajchavan2212/hand-gesture-recognition)

**Run the project directly in your browser!**

- No Python installation required for the online demo.
- Allow webcam permission to start hand detection.
- View real-time green hand landmarks and finger counts.

**Live Space:** https://huggingface.co/spaces/Ravirajchavan2212/hand-gesture-recognition

---

## 📌 Project Overview

Hand Gesture Recognition is a computer vision project that detects and tracks human hands in real time using a webcam.

The project uses Google's MediaPipe Hand Landmarker model to identify 21 landmarks on each hand. These landmarks are analyzed using geometric calculations to estimate the number of open fingers.

The project includes a Python implementation and a browser-based implementation.

## ✨ Features

- Real-time hand detection.
- Detection of up to two hands.
- Tracking of 21 hand landmarks.
- Green landmark and hand connection visualization.
- Finger counting from 0 to 5.
- Live webcam processing.
- Browser-based AI demonstration.
- Start Camera and Stop Camera controls.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Application development |
| OpenCV | Image and video processing |
| MediaPipe | AI-based hand detection |
| JavaScript | Browser-based AI processing |
| HTML | Webpage structure |
| CSS | Webpage design |
| Hugging Face Spaces | Online deployment |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Hand-Gesture-Recognition/
│
├── hand_detction.py
├── main.py
├── webcam.py
├── hand_landmarker.task
├── app.py
├── requirements.txt
│
├── index.html
├── style.css
├── script.js
│
└── README.md
```

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Ravirajchavan2212/Hand-Gesture-Recognition.git
```

### 2. Navigate to the project folder

```bash
cd Hand-Gesture-Recognition
```

### 3. Install dependencies

```bash
pip install opencv-python mediapipe numpy gradio
```

### 4. Run the Python application

For the Gradio application:

```bash
python app.py
```

For the hand detection application:

```bash
python main.py
```

**Note:** Keep `hand_landmarker.task` in the appropriate project directory. The browser implementation uses its own JavaScript and HTML files.

## 🧠 How It Works

1. The webcam captures a live video stream.
2. MediaPipe detects the hand using its AI model.
3. The model identifies 21 hand landmarks.
4. The application analyzes landmark coordinates and joint geometry.
5. Finger-counting logic estimates the number of open fingers.
6. The detected hand landmarks and finger count are displayed.

## 🎯 Learning Outcomes

Through this project, I explored:

- Fundamentals of Computer Vision.
- Working with AI models using MediaPipe.
- Real-time video processing using OpenCV.
- Hand landmark detection.
- Geometric calculations for finger recognition.
- JavaScript-based browser AI applications.
- Deploying applications using Hugging Face Spaces.
- Version control using Git and GitHub.

## 🔮 Future Improvements

- Recognition of predefined hand gestures.
- Alphabet recognition using hand signs.
- Sign language recognition.
- Improved accuracy across different hand orientations.
- Voice output for recognized gestures.

## 👨‍💻 Author

**Raviraj Chavan**

Second-Year B.Tech – Electronics and Telecommunication Engineering

Walchand Institute of Technology, Solapur

- **GitHub:** [Ravirajchavan2212](https://github.com/Ravirajchavan2212)
- **Live Project:** [Hand Gesture Recognition Demo](https://huggingface.co/spaces/Ravirajchavan2212/hand-gesture-recognition)

---

⭐ If you find this project interesting, explore the repository and try the live demo!

**Thank you for visiting!**
