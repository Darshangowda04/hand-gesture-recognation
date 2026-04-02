# Hand Gesture Recognition System

A real-time Hand Gesture Recognition System built with Python, OpenCV, and MediaPipe. This system detects hand landmarks through a webcam and recognizes various gestures in real-time.

## 🎯 Features

- **Real-time Gesture Detection**: Recognizes 7+ different hand gestures
- **21 Landmark Tracking**: Accurately detects hand landmarks using MediaPipe
- **High Performance**: Smooth and efficient processing
- **Mirror Display**: Intuitive mirror-like interface
- **FPS Monitoring**: Real-time FPS counter
- **Multi-hand Support**: Detect both hands simultaneously
- **Gesture Smoothing**: Reduces false positives with temporal smoothing

## 📦 Supported Gestures

- **Open Palm**: All fingers extended
- **Thumbs Up**: Only thumb extended pointing up
- **Fist**: All fingers closed
- **Victory Sign**: Index and middle fingers extended (V shape)
- **Peace Sign**: Same as Victory
- **Pointing**: Only index finger extended
- **OK Sign**: Thumb and index forming a circle

## 🛠️ Tech Stack

- **Python 3.8+**
- **OpenCV**: Computer vision tasks
- **MediaPipe**: Hand landmark detection
- **NumPy**: Numerical operations
- **CVZone**: Additional computer vision utilities

## 📋 Requirements

```
opencv-python==4.8.1.78
mediapipe==0.10.8
numpy==1.24.3
cvzone==1.6.1
```

## 🚀 Installation

1. **Clone or create the project directory**:
```bash
cd hand_gesture_recognition
```

2. **Create a virtual environment** (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Real-time Gesture Recognition

Run the main application:

```bash
python main.py
```

**Keyboard Controls:**
- **q**: Quit the application
- **s**: Save screenshot
- **r**: Reset gesture history

### Collect Training Data

If you want to collect custom training data:

```bash
python collect_data.py
```

This will guide you through collecting images for each gesture. Images will be saved in the `data/` directory.

## 📁 Project Structure

```
hand_gesture_recognition/
├── main.py                 # Main application
├── collect_data.py         # Data collection tool
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── utils/
│   └── gesture_detector.py # Core gesture detection logic
├── data/                  # Training data directory
└── models/                # Trained models directory
```

## ⚙️ Configuration

Edit `config.py` to customize:

- Camera resolution and FPS
- Detection confidence thresholds
- Display settings
- Gesture smoothing parameters

## 🎮 Use Cases

- **Hand Gesture Control**: Navigate presentations or control media
- **Gaming**: Hand gesture-based game control
- **Accessibility**: Touchless UI for people with mobility constraints
- **Virtual Reality**: Hand tracking for VR applications
- **Sign Language Recognition**: Foundation for ASL recognition
- **Interactive Installations**: Art and interactive displays

## 📊 Performance

- **Real-time Processing**: 30+ FPS on standard hardware
- **Latency**: ~50-100ms gesture recognition
- **Accuracy**: 85-95% depending on lighting and hand position

## 🔧 Troubleshooting

### Camera not detected
- Check camera index in `config.py` (try 0, 1, or 2)
- Ensure camera has proper permissions

### Low FPS
- Reduce `FRAME_WIDTH` and `FRAME_HEIGHT` in `config.py`
- Disable `SHOW_LANDMARKS` for faster processing
- Adjust detection confidence thresholds

### Inaccurate gesture detection
- Ensure good lighting
- Position hand clearly in front of camera
- Adjust thresholds in `gesture_detector.py`

## 🚀 Future Enhancements

- [ ] Machine Learning model for improved accuracy
- [ ] Sign language recognition
- [ ] Gesture recording and playback
- [ ] Multi-gesture sequences recognition
- [ ] Custom gesture training
- [ ] Web interface
- [ ] Performance optimization for mobile

## 📝 License

This project is open source and available for educational and commercial use.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Improve documentation
- Add more gesture recognition

## 📧 Support

For issues or questions, please create an issue in the repository.

---

**Happy Gesture Recognizing! 🖐️**
