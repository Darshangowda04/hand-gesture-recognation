# Installation & Setup Guide

## System Requirements

- **OS**: Windows 10+, macOS, Linux
- **Python**: 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended)
- **GPU**: Optional (for faster processing)
- **Webcam**: Required for real-time detection

## Step-by-Step Installation

### 1. Clone or Create Project

```bash
cd hand_gesture_recognition
```

### 2. Create Virtual Environment (Recommended)

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

#### On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Verification Steps

### Check Installation
```bash
python -c "import cv2; import mediapipe; import numpy; print('✓ All packages installed')"
```

### Test Camera
```bash
python quick_start.py
# Select option 1 to test camera
```

## Running the Application

### Option 1: Using Quick Start Menu (Recommended)

```bash
python quick_start.py
```

Then select option 1 to start the real-time gesture recognition.

### Option 2: Direct Execution

```bash
python main.py
```

## First Run Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed successfully
- [ ] Camera is connected and working
- [ ] No permission errors
- [ ] Application window appears

## Common Issues & Solutions

### Issue 1: "No module named 'cv2'"

**Solution:**
```bash
pip install --upgrade opencv-python
```

### Issue 2: "No module named 'mediapipe'"

**Solution:**
```bash
pip install --upgrade mediapipe
```

### Issue 3: Camera Not Detected

**Try:**
1. Check if camera is connected
2. Test camera with other applications
3. Change camera index in `config.py`:
   ```python
   CAMERA_INDEX = 0  # Try 0, 1, or 2
   ```

### Issue 4: Low FPS Performance

**Optimize in `config.py`:**
```python
# Reduce resolution
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Disable landmarks drawing
SHOW_LANDMARKS = False

# Disable FPS display
SHOW_FPS = False
```

### Issue 5: Inaccurate Gesture Detection

**Improve accuracy:**
1. Increase lighting
2. Keep hand fully visible
3. Adjust thresholds in `gesture_detector.py`
4. Move closer to camera for better landmark detection

## Configuration Tips

### For Better Accuracy
```python
# In config.py
MIN_DETECTION_CONFIDENCE = 0.8  # Higher = more strict
MIN_TRACKING_CONFIDENCE = 0.7
GESTURE_HISTORY_SIZE = 7  # More history = smoother but slower
```

### For Better Performance
```python
# In config.py
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
SHOW_LANDMARKS = False
GESTURE_SMOOTHING = False
```

### For Better UI
```python
# In config.py
SHOW_FPS = True
SHOW_GESTURE_HISTORY = True
SHOW_LANDMARKS = True
```

## GPU Acceleration (Optional)

For faster processing with compatible GPU:

### NVIDIA GPU with CUDA:
```bash
pip install opencv-python-headless
pip install tensorflow-gpu
```

### Apple Silicon/M1/M2:
MediaPipe already optimized for Metal acceleration.

## Development Setup

If you want to modify or extend the project:

```bash
# Install development dependencies
pip install pytest pylint black flake8

# Format code
black *.py utils/*.py

# Check code quality
pylint main.py utils/gesture_detector.py
```

## Troubleshooting Resources

- **MediaPipe Issues**: https://google.github.io/mediapipe/
- **OpenCV Issues**: https://docs.opencv.org/
- **CVZone Issues**: https://github.com/cvzone/cvzone

## Next Steps

1. **Run the application**: `python quick_start.py`
2. **Test gestures**: Try different hand gestures in front of camera
3. **Collect data**: Use `collect_data.py` to gather training data
4. **Customize**: Modify `config.py` for your needs
5. **Extend**: Add new gestures in `gesture_detector.py`

## Support

For issues or questions:
1. Check DEVELOPMENT.md for technical details
2. Review README.md for feature documentation
3. Test with debug_analyzer.py for detailed information
4. Check camera and lighting conditions

---

Happy Coding! 🚀
