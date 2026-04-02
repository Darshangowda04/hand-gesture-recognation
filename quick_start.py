#!/usr/bin/env python3
"""
Quick Start Guide - Hand Gesture Recognition System
Run this script for interactive setup and testing
"""

import os
import sys
import subprocess


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")


def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✓ Python {version.major}.{version.minor} detected")
    return True


def install_dependencies():
    """Install required packages"""
    print_header("Installing Dependencies")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except Exception as e:
        print(f"❌ Error installing dependencies: {e}")
        return False


def test_imports():
    """Test if all required packages can be imported"""
    print_header("Testing Imports")
    
    packages = {
        'cv2': 'OpenCV',
        'mediapipe': 'MediaPipe',
        'numpy': 'NumPy',
        'cvzone': 'CVZone'
    }
    
    all_ok = True
    for pkg, name in packages.items():
        try:
            __import__(pkg)
            print(f"✓ {name} imported successfully")
        except ImportError:
            print(f"❌ {name} not found")
            all_ok = False
    
    return all_ok


def test_camera():
    """Test camera availability"""
    print_header("Testing Camera")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Camera detected and accessible")
            for i in range(5):
                ret, _ = cap.read()
                if ret:
                    print(f"✓ Frame {i+1} captured successfully")
            cap.release()
            return True
        else:
            print("❌ Camera not accessible")
            return False
    except Exception as e:
        print(f"❌ Camera test failed: {e}")
        return False


def show_menu():
    """Show main menu"""
    print_header("Hand Gesture Recognition - Quick Start")
    
    menu_options = {
        '1': ('Run Real-time Gesture Recognition', 'main.py'),
        '2': ('Collect Training Data', 'collect_data.py'),
        '3': ('Run Debug Analyzer', 'debug_analyzer.py'),
        '4': ('Read Documentation', 'README.md'),
        '5': ('View Project Structure', None),
        '6': ('Exit', None)
    }
    
    for key, (description, _) in menu_options.items():
        print(f"  {key}. {description}")
    
    return menu_options


def show_project_structure():
    """Display project structure"""
    structure = """
    hand_gesture_recognition/
    ├── main.py                      # Main real-time application
    ├── collect_data.py              # Data collection tool
    ├── debug_analyzer.py            # Debug and analysis tool
    ├── config.py                    # Configuration settings
    ├── requirements.txt             # Python dependencies
    ├── __init__.py                  # Package initialization
    ├── README.md                    # Full documentation
    ├── DEVELOPMENT.md               # Development guide
    ├── quick_start.py              # This file
    ├── utils/
    │   └── gesture_detector.py      # Core gesture detection
    ├── data/                        # Training data
    │   ├── open_palm/
    │   ├── thumbs_up/
    │   ├── fist/
    │   └── ...
    └── models/                      # Trained models
    """
    print(structure)


def run_script(script_name):
    """Run a Python script"""
    try:
        subprocess.run([sys.executable, script_name], check=True)
    except KeyboardInterrupt:
        print("\n✓ Script interrupted")
    except Exception as e:
        print(f"❌ Error running script: {e}")


def view_readme():
    """View README in terminal"""
    try:
        with open('README.md', 'r') as f:
            print(f.read())
    except FileNotFoundError:
        print("❌ README.md not found")


def main():
    """Main application loop"""
    
    print("\n🖐️  Welcome to Hand Gesture Recognition System\n")
    
    # Initial setup checks
    if not check_python_version():
        return
    
    if not os.path.exists('requirements.txt'):
        print("❌ requirements.txt not found. Make sure you're in the project root directory.")
        return
    
    while True:
        menu_options = show_menu()
        
        user_input = input("Select an option (1-6): ").strip()
        
        if user_input == '1':
            print("\n🎥 Starting Real-time Gesture Recognition...")
            run_script('main.py')
        
        elif user_input == '2':
            print("\n📸 Starting Data Collection Tool...")
            run_script('collect_data.py')
        
        elif user_input == '3':
            print("\n🔍 Starting Debug Analyzer...")
            run_script('debug_analyzer.py')
        
        elif user_input == '4':
            print("\n📖 README:\n")
            view_readme()
            input("\nPress Enter to continue...")
        
        elif user_input == '5':
            print("\n📁 Project Structure:")
            show_project_structure()
            input("\nPress Enter to continue...")
        
        elif user_input == '6':
            print("\n✓ Goodbye! 👋")
            break
        
        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()
