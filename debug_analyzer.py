import cv2
import mediapipe as mp
import numpy as np
from utils.gesture_detector import GestureDetector
import config


class AdvancedGestureAnalyzer:
    """Advanced analysis and debugging tool for gesture detection"""
    
    def __init__(self):
        """Initialize analyzer"""
        self.gesture_detector = GestureDetector()
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
    
    def draw_hand_info(self, frame, hand_landmarks, hand_index):
        """Draw detailed hand information"""
        landmarks = self.gesture_detector.get_hand_landmarks_list(
            hand_landmarks, frame.shape[1], frame.shape[0]
        )
        
        # Draw all landmarks with numbers
        for idx, landmark in enumerate(landmarks):
            cv2.circle(frame, landmark, 5, (0, 255, 0), -1)
            cv2.putText(frame, str(idx), (landmark[0] + 5, landmark[1] - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 0), 1)
        
        # Draw landmark names
        landmark_names = [
            "Wrist", "Thumb1", "Thumb2", "Thumb3", "ThumbTip",
            "Index1", "Index2", "Index3", "IndexTip",
            "Middle1", "Middle2", "Middle3", "MiddleTip",
            "Ring1", "Ring2", "Ring3", "RingTip",
            "Pinky1", "Pinky2", "Pinky3", "PinkyTip"
        ]
        
        y_offset = 30 + (hand_index * 400)
        cv2.putText(frame, f"Hand {hand_index + 1} Landmarks:", (10, y_offset),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        
        for idx, (name, landmark) in enumerate(zip(landmark_names, landmarks)):
            text = f"{name}: {landmark}"
            cv2.putText(frame, text, (10, y_offset + 20 + (idx * 15)),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        
        return frame
    
    def run_debug_mode(self):
        """Run in debug mode with detailed information"""
        print("Debug Mode - Landmark Analysis")
        print("Press 'q' to quit")
        
        while True:
            success, frame = self.cap.read()
            if not success:
                break
            
            frame = cv2.flip(frame, 1)
            h, w, c = frame.shape
            
            results = self.gesture_detector.get_hand_landmarks(frame)
            
            if results.multi_hand_landmarks:
                for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                    self.gesture_detector.draw_landmarks(frame, hand_landmarks)
                    # Draw detailed info might be too crowded, so just draw landmarks
            
            cv2.imshow("Debug Mode - Landmark Analysis", frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        self.cap.release()
        self.gesture_detector.release()
        cv2.destroyAllWindows()


def main():
    """Main entry point"""
    analyzer = AdvancedGestureAnalyzer()
    analyzer.run_debug_mode()


if __name__ == "__main__":
    main()
