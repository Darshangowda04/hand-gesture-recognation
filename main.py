import cv2
import time
from utils.gesture_detector import GestureDetector, draw_gesture_on_frame
import config


class GestureRecognitionApp:
    """Real-time Hand Gesture Recognition Application"""
    
    def __init__(self):
        """Initialize the application"""
        self.gesture_detector = GestureDetector()
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        self.cap.set(cv2.CAP_PROP_FPS, config.FPS)
        
        # FPS tracking
        self.fps_time = time.time()
        self.frame_count = 0
        
        print("✓ Hand Gesture Recognition App Initialized")
        print("✓ Press 'q' to quit, 's' to save screenshot, 'r' to reset")
    
    def process_frame(self, frame):
        """Process a single frame for gesture detection"""
        # Flip frame for mirror effect
        if config.FLIP_FRAME:
            frame = cv2.flip(frame, 1)
        
        h, w, c = frame.shape
        
        # Get hand landmarks
        results = self.gesture_detector.get_hand_landmarks(frame)
        
        gestures = []
        
        if results.multi_hand_landmarks:
            for hand_idx, (hand_landmarks, handedness) in enumerate(zip(results.multi_hand_landmarks, results.multi_handedness)):
                # Draw landmarks
                if config.SHOW_LANDMARKS:
                    self.gesture_detector.draw_landmarks(frame, hand_landmarks, handedness)
                
                # Detect gesture
                gesture = self.gesture_detector.detect_gesture(hand_landmarks, w, h)
                
                # Smooth gesture if enabled
                if config.GESTURE_SMOOTHING:
                    gesture = self.gesture_detector.smooth_gesture(gesture)
                
                # Count fingers
                finger_count = self.gesture_detector.count_fingers(hand_landmarks, w, h)
                
                # Detect waving
                is_waving = self.gesture_detector.detect_waving(hand_landmarks, w, h, hand_idx)
                
                gestures.append({
                    'gesture': gesture,
                    'handedness': handedness.classification[0].label,
                    'finger_count': finger_count,
                    'is_waving': is_waving
                })
        
        # Display hand information
        for idx, gesture_info in enumerate(gestures):
            y_pos = 50 + (idx * 100)  # Increased spacing for more info
            hand_label = f"({gesture_info['handedness']})"
            
            # Gesture name
            text = f"Gesture: {gesture_info['gesture'].value} {hand_label}"
            cv2.putText(frame, text, (20, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 
                       config.FONT_SIZE, config.FONT_COLOR, config.FONT_THICKNESS)
            
            # Finger count
            finger_text = f"Fingers: {gesture_info['finger_count']}"
            cv2.putText(frame, finger_text, (20, y_pos + 30), cv2.FONT_HERSHEY_SIMPLEX,
                       config.FONT_SIZE, (255, 100, 0), config.FONT_THICKNESS)
            
            # Waving status
            wave_text = "🖐️ WAVING" if gesture_info['is_waving'] else "Still"
            wave_color = (0, 255, 255) if gesture_info['is_waving'] else (100, 100, 100)  # Yellow if waving, gray if still
            cv2.putText(frame, wave_text, (20, y_pos + 60), cv2.FONT_HERSHEY_SIMPLEX,
                       config.FONT_SIZE, wave_color, config.FONT_THICKNESS)
        
        # Display FPS
        if config.SHOW_FPS:
            self.frame_count += 1
            current_time = time.time()
            if current_time - self.fps_time >= 1:
                fps = self.frame_count / (current_time - self.fps_time)
                self.frame_count = 0
                self.fps_time = current_time
                self.current_fps = fps
            else:
                fps = getattr(self, 'current_fps', 0)
            
            cv2.putText(frame, f"FPS: {fps:.1f}", (w - 150, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        return frame
    
    def run(self):
        """Run the application"""
        screenshot_count = 0
        
        while True:
            success, frame = self.cap.read()
            
            if not success:
                print("Failed to read frame")
                break
            
            # Process frame
            processed_frame = self.process_frame(frame)
            
            # Display frame
            cv2.imshow("Hand Gesture Recognition", processed_frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):  # Quit
                print("✓ Quitting application...")
                break
            elif key == ord('s'):  # Save screenshot
                screenshot_count += 1
                filename = f"screenshot_{screenshot_count}.jpg"
                cv2.imwrite(filename, processed_frame)
                print(f"✓ Screenshot saved: {filename}")
            elif key == ord('r'):  # Reset gesture history
                self.gesture_detector.gesture_history.clear()
                print("✓ Gesture history reset")
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        self.cap.release()
        self.gesture_detector.release()
        cv2.destroyAllWindows()
        print("✓ Resources cleaned up. Application closed.")


def main():
    """Main entry point"""
    app = GestureRecognitionApp()
    app.run()


if __name__ == "__main__":
    main()
