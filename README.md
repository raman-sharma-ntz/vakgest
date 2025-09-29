# VākGest

VākGest is a Windows desktop application built with Python that enables users to control their system using voice commands and hand gestures. It features a modern UI, real-time status display, logging, and robust error handling.

## Features

1. **UI**

   - Status display: Listening / Idle / Processing
   - Log area: Shows recognized commands, gestures, and actions performed
   - Built with PySide6 for a modern desktop experience

2. **Voice Commands (Microphone)**

   - Natural language support: e.g. "please open browser", "decrease volume", "close the window", etc.
   - "Open Notepad" → Launch Notepad
   - "Open Browser" → Launch default browser
   - "Close Window" → Close the active window
   - "Volume Up / Volume Down" → Adjust system volume (pycaw)
   - Fuzzy matching and intent extraction for commands
   - Handles unrecognized commands gracefully
   - Robust error handling and logging for all actions
   - Uses `speech_recognition`, `pyaudio`, `pygetwindow`, `pycaw`

3. **Gesture Recognition (Webcam)**

   - Open Palm: Swipe left/right, minimize/maximize windows, and double click
   - Fist: Control mouse
   - One Finger (Fist): Single click
   - Two Fingers (Fist): Double click
   - Move Hand with Fist: Move mouse pointer
   - Gesture actions are context-sensitive to avoid conflicts
   - Uses `mediapipe` and `opencv-python`

4. **System Control (Windows)**

   - Launch apps using `subprocess`
   - Mouse/keyboard control using `pyautogui`
   - Window management using `pygetwindow`
   - Volume control using `pycaw`

5. **Error Handling**

   - Logs unrecognized commands/gestures
   - Handles microphone/camera permission errors
   - Debounces repeated gestures/commands
   - Logs and handles system errors for all actions

6. **Testing**
   - Unit tests for voice command parser and gesture recognition logic
   - Simulates invalid commands, multiple gestures, and noisy input

## Troubleshooting

If you encounter issues with gesture-based window actions (e.g., swipe, minimize/maximize), ensure the `keyboard` module is installed:

```bash
pip install keyboard
```

If the webcam or microphone is not detected, check device permissions and ensure no other application is using them.

All errors and warnings are logged in the application's log area. Review logs for details on unrecognized commands, permission errors, or missing dependencies.

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install PySide6 speechrecognition pyaudio mediapipe opencv-python pyautogui pygetwindow pycaw
   ```
2. **Run the application:**
   ```bash
   python src/vakgest_ui.py
   ```
3. **Run tests:**
   ```bash
   python -m unittest discover tests
   ```

## Testing

To run unit tests for voice and gesture logic:

```bash
python -m unittest discover tests
```

Tests cover:

- Voice command parsing (launching apps, browser, closing window, unrecognized commands)
- Gesture recognition (fist detection)

## Development Process

- User prompt: Build a Windows desktop app named “VākGest” with voice and gesture control, modern UI, error handling, and unit tests.
- Step-by-step implementation tracked via TODOs and version control.
- Voice command handling supports natural language, fuzzy matching, and robust error handling.
- All features and instructions documented in this README and `development-process.md`.

## Contact

For issues or suggestions, please open an issue in the repository.

## Issue Tracking

See [issues.md](issues.md) for a list of solved and open issues, user prompts, and solutions.

## Recent Improvements

- Gesture logic refined to avoid conflicts and make actions more intuitive
- Documentation and screenshots updated for all major steps
- Issue tracking added for transparency and future development
