"""
Configuration settings for Hand Gesture Recognition System
"""

# Camera settings
CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
FPS = 30

# MediaPipe settings
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.5
MAX_NUM_HANDS = 2

# Display settings
SHOW_FPS = True
SHOW_LANDMARKS = True
SHOW_GESTURE_HISTORY = True
GESTURE_SMOOTHING = True
GESTURE_HISTORY_SIZE = 5

# Performance settings
FLIP_FRAME = True  # Flip horizontally like a mirror

# Gesture detection
GESTURE_CONFIDENCE_THRESHOLD = 0.6

# Font settings
FONT_SIZE = 1.2
FONT_COLOR = (0, 255, 0)  # BGR format - Green
FONT_THICKNESS = 2
