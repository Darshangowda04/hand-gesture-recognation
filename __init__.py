"""
__init__.py - Hand Gesture Recognition Package
"""

__version__ = "1.0.0"
__author__ = "Developer"
__description__ = "Real-time Hand Gesture Recognition using MediaPipe"

from utils.gesture_detector import GestureDetector, Gesture

__all__ = ['GestureDetector', 'Gesture']
