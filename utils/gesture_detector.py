import cv2
import mediapipe as mp
import numpy as np
from enum import Enum
import math


class Gesture(Enum):
    """Available gestures to recognize"""
    OPEN_PALM = "Open Palm"
    THUMBS_UP = "Thumbs Up"
    FIST = "Fist"
    VICTORY = "Victory Sign"
    PEACE = "Peace"
    POINTING = "Pointing"
    OK = "OK Sign"
    WAVING = "Waving Goodbye"
    FINGER_COUNTING = "Finger Count"
    UNKNOWN = "Unknown"


class GestureDetector:
    """Real-time hand gesture recognition using MediaPipe"""
    
    def __init__(self):
        """Initialize MediaPipe hand detector"""
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.gesture_history = []
        self.history_size = 5  # For smoothing gestures
        
        # Hand position tracking for waving detection
        self.hand_positions = {0: [], 1: []}  # Track positions for each hand
        self.position_history_size = 20  # Number of frames to track
        self.wave_count = {0: 0, 1: 0}  # Count waves per hand
        self.last_wave_time = {0: 0, 1: 0}
        
    def get_hand_landmarks(self, frame):
        """Extract hand landmarks from frame"""
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        return results
    
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def get_hand_landmarks_list(self, hand_landmarks, frame_width, frame_height):
        """Convert MediaPipe landmarks to list of (x, y) coordinates"""
        landmarks = []
        for landmark in hand_landmarks.landmark:
            x = int(landmark.x * frame_width)
            y = int(landmark.y * frame_height)
            landmarks.append((x, y))
        return landmarks
    
    def detect_gesture(self, hand_landmarks, frame_width, frame_height):
        """Detect gesture from hand landmarks
        
        Landmark indices:
        0: Wrist
        4: Thumb Tip
        8: Index Tip
        12: Middle Tip
        16: Ring Tip
        20: Pinky Tip
        """
        landmarks = self.get_hand_landmarks_list(hand_landmarks, frame_width, frame_height)
        
        # Get tip positions
        thumb_tip = landmarks[4]
        index_tip = landmarks[8]
        middle_tip = landmarks[12]
        ring_tip = landmarks[16]
        pinky_tip = landmarks[20]
        
        # Get base positions
        thumb_base = landmarks[2]
        index_base = landmarks[6]
        middle_base = landmarks[10]
        ring_base = landmarks[14]
        pinky_base = landmarks[18]
        wrist = landmarks[0]
        
        # Calculate distances for finger extension
        thumb_extended = self.calculate_distance(thumb_tip, thumb_base) > self.calculate_distance(thumb_base, wrist) * 0.5
        index_extended = index_tip[1] < index_base[1] - 30  # Tip above base
        middle_extended = middle_tip[1] < middle_base[1] - 30
        ring_extended = ring_tip[1] < ring_base[1] - 30
        pinky_extended = pinky_tip[1] < pinky_base[1] - 30
        
        # Gesture recognition logic
        
        # FIST - all fingers closed
        if not any([thumb_extended, index_extended, middle_extended, ring_extended, pinky_extended]):
            return Gesture.FIST
        
        # OPEN PALM - all fingers extended
        if all([thumb_extended, index_extended, middle_extended, ring_extended, pinky_extended]):
            return Gesture.OPEN_PALM
        
        # THUMBS UP - only thumb extended and pointing up
        if thumb_extended and not any([index_extended, middle_extended, ring_extended, pinky_extended]):
            if thumb_tip[1] < thumb_base[1]:  # Thumb pointing up
                return Gesture.THUMBS_UP
        
        # PEACE/VICTORY - index and middle extended, others closed
        if index_extended and middle_extended and not ring_extended and not pinky_extended:
            # Check if fingers are apart (V shape)
            distance_between = self.calculate_distance(index_tip, middle_tip)
            if distance_between > 40:
                return Gesture.VICTORY
        
        # OK SIGN - thumb and index forming circle, others extended
        thumb_index_distance = self.calculate_distance(thumb_tip, index_tip)
        if thumb_index_distance < 50 and middle_extended and ring_extended and pinky_extended:
            return Gesture.OK
        
        # POINTING - only index extended
        if index_extended and not middle_extended and not ring_extended and not pinky_extended:
            return Gesture.POINTING
        
        return Gesture.UNKNOWN
    
    def count_fingers(self, hand_landmarks, frame_width, frame_height):
        """Count how many fingers are extended (0-5)
        
        Uses hand size as reference for accurate detection regardless of distance.
        
        Returns:
            int: Number of extended fingers (0-5)
        """
        landmarks = self.get_hand_landmarks_list(hand_landmarks, frame_width, frame_height)
        
        # Calculate hand size as reference (wrist to middle finger tip)
        wrist = landmarks[0]
        middle_tip = landmarks[12]
        hand_size = self.calculate_distance(wrist, middle_tip)
        
        # Threshold for finger extension (relative to hand size)
        extension_threshold = hand_size * 0.15  # 15% of hand size
        
        fingers_extended = 0
        
        # Check THUMB - special case, uses different logic
        # Compare tip position to MCP position horizontally and vertically
        thumb_tip = landmarks[4]
        thumb_pip = landmarks[3]
        thumb_distance = self.calculate_distance(thumb_tip, thumb_pip)
        # Thumb needs significant distance to be considered extended
        if thumb_distance > extension_threshold * 1.2:
            fingers_extended += 1
        
        # Check other 4 fingers (Index, Middle, Ring, Pinky)
        # For each finger: (tip_idx, pip_idx, mcp_idx)
        finger_configs = [
            (8, 6, 5),    # Index
            (12, 10, 9),  # Middle
            (16, 14, 13), # Ring
            (20, 18, 17)  # Pinky
        ]
        
        for tip_idx, pip_idx, mcp_idx in finger_configs:
            tip = landmarks[tip_idx]
            pip = landmarks[pip_idx]
            mcp = landmarks[mcp_idx]
            
            # Distance from tip to PIP joint
            tip_to_pip = self.calculate_distance(tip, pip)
            
            # Distance from PIP to MCP joint (represents closed finger length)
            pip_to_mcp = self.calculate_distance(pip, mcp)
            
            # Finger is extended if tip is significantly beyond the PIP joint
            # We check if the extension is more than the PIP-MCP segment
            if tip_to_pip > pip_to_mcp * 0.8:
                fingers_extended += 1
        
        return fingers_extended
    
    def detect_waving(self, hand_landmarks, frame_width, frame_height, hand_index=0):
        """Detect if hand is waving
        
        Args:
            hand_landmarks: MediaPipe hand landmarks
            frame_width: Frame width
            frame_height: Frame height
            hand_index: Index of hand (0 or 1)
            
        Returns:
            bool: True if hand is waving
        """
        landmarks = self.get_hand_landmarks_list(hand_landmarks, frame_width, frame_height)
        
        # Use wrist position (landmark 0) to track hand movement
        wrist_pos = landmarks[0]
        
        # Store hand position
        self.hand_positions[hand_index].append(wrist_pos)
        
        # Keep only last N positions
        if len(self.hand_positions[hand_index]) > self.position_history_size:
            self.hand_positions[hand_index].pop(0)
        
        # Need enough history to detect waving
        if len(self.hand_positions[hand_index]) < 15:
            return False
        
        # Analyze horizontal movement (x-axis changes)
        positions = self.hand_positions[hand_index]
        x_positions = [pos[0] for pos in positions]
        
        # Count direction changes (left-right, right-left)
        direction_changes = 0
        for i in range(1, len(x_positions) - 1):
            # Check if direction changed (going left then right, or vice versa)
            if (x_positions[i] - x_positions[i-1]) * (x_positions[i+1] - x_positions[i]) < 0:
                direction_changes += 1
        
        # If there are enough direction changes, it's waving
        # Waving typically has 3-4+ direction changes in 20 frames
        is_waving = direction_changes >= 3
        
        return is_waving
    
    def is_hand_open(self, hand_landmarks, frame_width, frame_height):
        """Check if hand is open (all fingers extended)
        
        Returns:
            bool: True if hand is open
        """
        return self.count_fingers(hand_landmarks, frame_width, frame_height) == 5
    
    def smooth_gesture(self, current_gesture):
        """Smooth gesture detection using history"""
        self.gesture_history.append(current_gesture)
        if len(self.gesture_history) > self.history_size:
            self.gesture_history.pop(0)
        
        # Return most common gesture
        gesture_counts = {}
        for g in self.gesture_history:
            gesture_counts[g] = gesture_counts.get(g, 0) + 1
        
        return max(gesture_counts, key=gesture_counts.get)
    
    def draw_landmarks(self, frame, hand_landmarks, handedness=None):
        """Draw hand landmarks and connections on frame"""
        if hand_landmarks:
            self.mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS
            )
        return frame
    
    def release(self):
        """Release resources"""
        self.hands.close()


def draw_gesture_on_frame(frame, gesture, confidence=None, position=(50, 100)):
    """Draw gesture text on frame"""
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1.2
    color = (0, 255, 0)  # Green
    thickness = 2
    
    text = f"Gesture: {gesture.value}"
    if confidence:
        text += f" ({confidence:.2f}%)"
    
    cv2.putText(frame, text, position, font, font_scale, color, thickness)
    return frame
