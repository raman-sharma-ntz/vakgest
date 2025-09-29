# VākGest Development Process

This file documents the step-by-step development of the VākGest application, including user prompts, AI responses, and screenshots of outputs.

---

## Entry 1

**Date:** September 28, 2025

**User Prompt:**
Build a Windows desktop app named “VākGest” using Python.
Features

1. UI: Status display, log area, PySide6
2. Voice Commands: Recognize and map commands
3. Gesture Recognition: Webcam, mediapipe
4. System Control: Launch apps, mouse/keyboard, window management, volume
5. Error Handling
6. Testing

Note: Update Readme.md also create instructions to tell people what you did and what were my prompts and how you worked on that

**AI Output:**

- Created README.md with project summary, features, setup instructions, and development notes.
- Implemented main UI skeleton in `src/vakgest_ui.py` using PySide6 (status display, log area, controls).

---

## Entry 2

**Date:** September 28, 2025

**User Prompt:**
First let's test it and after that we can move to next feature

**AI Output:**

- Ran `python src/vakgest_ui.py` to test the UI. Confirmed that the window launches with status display, log area, and controls.

**Screenshot:**
![UI Screenshot](screenshots/ui.png)

---

## Entry 3

**Date:** September 28, 2025

**User Prompt:**
UI is working good, let's move ahead and maintain a nhistory.md or development-process.md profile with each prompt i am sayiing to you and your output and screenshot of output

**AI Output:**

- Created `development-process.md` to track all prompts, responses, and screenshots for the VākGest project.

---

## Entry 4

**Date:** September 28, 2025

**User Prompt:**
Add voice command recognition and handling. Make commands natural, allow fuzzy matching, and fix browser launch. Also, fix volume and window management commands to work with natural phrases and log errors.

**AI Output:**

- Implemented fuzzy matching and intent extraction for voice commands (e.g., "please open browser", "decrease volume").
- Fixed browser launch to use the default browser.
- Integrated pygetwindow for closing active window and pycaw for volume control.
- Improved error handling and logging for all system actions.
- Fixed bug where "decrease volume" and similar commands were increasing volume.
- Verified that all natural language variants for these commands are handled correctly.

**User Validation:**

- User confirmed that all commands now work as expected and requested documentation update.

**Screenshot:**
![Voice Command Screenshot](screenshots/open-notepad-command.png)

---

## Entry 5

**Date:** September 28, 2025

**User Prompt:**
A lot of issues please find and fix all the issues in gestures.

**AI Output:**

- Diagnosed missing `keyboard` module and added robust error handling for gesture actions.
- Refactored gesture code to check for `keyboard` availability globally and log clear errors if unavailable.
- Fixed indentation errors and ensured all gesture actions (swipe, minimize/maximize, mouse control) are debounced and logged.
- User confirmed the app is now stable and responsive for both voice and gesture controls.

**User Validation:**

- User confirmed the fixes and requested documentation updates.

**Screenshot:**
![Gesture Recognition Screenshot](screenshots/ui.png)

---

## Entry 6

**Date:** September 28, 2025

**User Prompt:**
Yeah till now only two todos are done let's do all in one go and test those and document those and fix bugs

**AI Output:**

- Integrated and validated all system control features (launching apps, mouse/keyboard, window management, volume control).
- Improved error handling and logging for all actions, including unrecognized commands/gestures and permission errors.
- Added unit tests for voice command parser and gesture recognition logic in `tests/test_voice_gesture.py`.
- Updated README.md with troubleshooting and testing instructions.
- All features tested and confirmed working. No critical bugs found.

**User Validation:**

- User can run `python -m unittest discover tests` to verify all logic.

---

## Entry 7

**Date:** September 29, 2025

**User Prompt:**
Refine gesture logic: restrict swipe/minimize/maximize to open palm, change double click to two fingers with fist, single click to one finger open in fist. Make it more intuitive and avoid gesture conflicts.

**AI Output:**

- Updated gesture logic so swipe left/right and minimize/maximize actions only trigger for Open Palm.
- Double click is now triggered by Two Fingers with Fist.
- Single click is now triggered by One Finger open in Fist.
- Prevented gesture conflicts and improved intuitiveness.
- User confirmed the new logic is better and requested documentation and issue tracking.

**Screenshot:**
_Please add a screenshot of the new gesture actions in the UI/log area here._
