# New Features: Finger Counting & Hand Waving

## Feature 1: Finger Counting 🖐️

### Overview
The system now displays the count of extended fingers in real-time. This is useful for:
- Creating hand-based number input interfaces
- Sign language recognition foundation
- Interactive games and applications
- Accessibility tools

### How It Works
- Tracks all 5 finger tips and their joint positions
- Determines if each finger is extended or closed
- Provides real-time count (0-5)

### Detection Logic
1. **Thumb**: Checked for horizontal distance from base
2. **Other Fingers**: Checked if tip is above base by 30+ pixels (y-axis)
3. **Result**: Count displayed on screen

### Use Cases
```
0 fingers = Fist (hand closed)
1 finger  = Pointing gesture
2 fingers = Peace/Victory sign
5 fingers = Open palm
```

### On Screen Display
```
Gesture: Open Palm (Right)
Fingers: 5
Still
```

---

## Feature 2: Hand Waving Detection 👋

### Overview
The system detects when a hand is waving (saying goodbye gesture). This includes:
- Left-right hand movement detection
- Multiple motion direction changes
- Real-time waving status display

### How It Works
1. **Position Tracking**: Stores wrist position for last 20 frames (~0.6 seconds at 30 FPS)
2. **Movement Analysis**: Analyzes horizontal (X-axis) movement
3. **Direction Changes**: Counts how many times movement direction changes
4. **Detection**: If ≥3 direction changes detected = waving

### Waving Pattern Recognition
```
Position History: [X1, X2, X3, X4, X5, X6, X7, X8...]
Motion:           → ← → ← → (direction changes = 4)
Status:           WAVING! 👋
```

### On Screen Display
When waving:
```
Gesture: Open Palm (Right)
Fingers: 5
🖐️ WAVING  <- Yellow text
```

When still:
```
Gesture: Open Palm (Right)
Fingers: 5
Still    <- Gray text
```

---

## Display Format

### Screen Layout (with new features)
```
┌─────────────────────────────────────────┐
│  FPS: 28.3                    [TOP]     │
├─────────────────────────────────────────┤
│                                         │
│  Gesture: Open Palm (Right)             │
│  Fingers: 5                             │
│  🖐️ WAVING                              │
│                                         │
│  Gesture: Thumbs Up (Left)              │
│  Fingers: 1                             │
│  Still                                  │
│                                         │
│  [Camera Feed with Hand Landmarks]      │
│                                         │
└─────────────────────────────────────────┘
```

---

## Technical Details

### Finger Counting Algorithm
```python
For each of 5 fingers:
  - Get tip position
  - Get base position
  - Calculate distance or angle
  - If extended: count++
Result: finger_count (0-5)
```

### Waving Detection Algorithm
```python
1. Collect wrist X positions over 20 frames
2. For each frame, check if direction changed
   sign(x[i+1] - x[i]) != sign(x[i] - x[i-1])
3. Count direction changes
4. If changes >= 3: Hand is waving
```

---

## Configuration Options

Add these to `config.py` for tuning:

```python
# Finger detection sensitivity (pixels)
FINGER_DETECTION_THRESHOLD = 30

# Waving detection
WAVING_HISTORY_SIZE = 20        # Frames to track
MIN_DIRECTION_CHANGES = 3       # Changes needed to detect waving
WAVING_DETECTION_ENABLED = True
```

---

## Examples & Testing

### Test 1: Finger Counting
1. Start the application
2. Show an open palm → See "Fingers: 5"
3. Close fingers one by one → Watch count decrease
4. Make a fist → See "Fingers: 0"

### Test 2: Hand Waving
1. Start the application
2. Hold hand still → See "Still" in gray
3. Wave hand left-right slowly → See "🖐️ WAVING" in yellow
4. Faster waving = faster detection

### Test 3: Combined
1. Extend thumb and index (2 fingers)
2. Wave the hand → See "Fingers: 2" + "🖐️ WAVING"

---

## Performance Impact

- **Finger Counting**: Minimal CPU impact (+5-10%)
- **Waving Detection**: Minimal CPU impact (+3-5%)
- **Combined**: Total impact ~10-15%
- **FPS**: Should remain 25-30+

---

## Future Enhancements

- [ ] Gesture speed detection (fast vs slow)
- [ ] Circular motion detection
- [ ] Complex gesture sequences
- [ ] Machine learning classifier for custom gestures
- [ ] Gesture recording and replay
- [ ] Finger individual tracking with labels

---

## Troubleshooting

### Issue: Finger count incorrect
- **Solution**: Improve lighting, keep hand fully in frame
- Adjust `FINGER_DETECTION_THRESHOLD` in gesture_detector.py

### Issue: Waving not detected
- **Solution**: Wave slower or more exaggerated left-right
- Increase `position_history_size` for longer tracking
- Decrease `MIN_DIRECTION_CHANGES` threshold

### Issue: False waving detection
- **Solution**: Keep hand steadier when not waving
- Increase `MIN_DIRECTION_CHANGES` threshold in code

---

Last Updated: April 2, 2026
