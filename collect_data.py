import cv2
import os
from utils.gesture_detector import GestureDetector, Gesture
import config


class DataCollector:
    """Collect training data for different gestures"""
    
    def __init__(self, data_dir="data"):
        """Initialize data collector"""
        self.gesture_detector = GestureDetector()
        self.cap = cv2.VideoCapture(config.CAMERA_INDEX)
        self.data_dir = data_dir
        
        # Create directories for each gesture
        os.makedirs(data_dir, exist_ok=True)
        for gesture in Gesture:
            gesture_path = os.path.join(data_dir, gesture.value.replace(" ", "_").lower())
            os.makedirs(gesture_path, exist_ok=True)
    
    def collect_gesture_data(self, gesture):
        """Collect images for a specific gesture"""
        gesture_dir = os.path.join(self.data_dir, gesture.value.replace(" ", "_").lower())
        existing_files = len(os.listdir(gesture_dir))
        image_count = 0
        collection_limit = 50  # Collect 50 images per gesture
        
        print(f"\nCollecting data for: {gesture.value}")
        print(f"Existing images: {existing_files}")
        print(f"Press 'c' to capture, 'q' to quit, 'd' to done collecting this gesture")
        
        while image_count < collection_limit:
            success, frame = self.cap.read()
            if not success:
                break
            
            frame = cv2.flip(frame, 1)
            h, w, c = frame.shape
            
            # Get hand landmarks
            results = self.gesture_detector.get_hand_landmarks(frame)
            
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    self.gesture_detector.draw_landmarks(frame, hand_landmarks)
            
            # Display info
            cv2.putText(frame, f"Gesture: {gesture.value}", (20, 40), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, f"Images collected: {image_count}/{collection_limit}", (20, 80),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, "Press 'c' to capture", (20, 120),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            
            cv2.imshow("Data Collection", frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('c'):  # Capture image
                filename = os.path.join(gesture_dir, f"{existing_files + image_count}.jpg")
                cv2.imwrite(filename, frame)
                print(f"✓ Image captured: {filename}")
                image_count += 1
            elif key == ord('d'):  # Done with this gesture
                break
            elif key == ord('q'):  # Quit
                return False
        
        print(f"✓ Collected {image_count} images for {gesture.value}")
        return True
    
    def start_collection(self):
        """Start interactive data collection"""
        print("Hand Gesture Recognition - Data Collection Tool")
        print("=" * 50)
        
        gestures_to_collect = [
            Gesture.OPEN_PALM,
            Gesture.THUMBS_UP,
            Gesture.FIST,
            Gesture.VICTORY,
            Gesture.POINTING,
            Gesture.OK
        ]
        
        for gesture in gestures_to_collect:
            if not self.collect_gesture_data(gesture):
                break
        
        self.cleanup()
        print("✓ Data collection completed!")
    
    def cleanup(self):
        """Clean up resources"""
        self.cap.release()
        self.gesture_detector.release()
        cv2.destroyAllWindows()


def main():
    """Main entry point"""
    collector = DataCollector()
    collector.start_collection()


if __name__ == "__main__":
    main()
