# VākGest Issues & Solutions

This file tracks known issues, user prompts, and solutions implemented during development.

---

## Issue 1: Gesture Conflicts

- **Prompt:** Fist gesture triggers swipe and mouse move at the same time.
- **Solution:** Restricted swipe/minimize/maximize actions to Open Palm only. Changed double click to Two Fingers with Fist, single click to One Finger open in Fist.
- **Status:** Fixed

---

## Issue 2: Missing keyboard module

- **Prompt:** ModuleNotFoundError: No module named 'keyboard'
- **Solution:** Added global check for keyboard module and user-friendly error logging. Actions requiring keyboard are disabled if not available.
- **Status:** Fixed

---

## Issue 3: QApplication error in tests

- **Prompt:** QWidget: Must construct a QApplication before a QWidget
- **Solution:** Initialized QApplication in test setup for unit tests.
- **Status:** Fixed

---

## Issue 4: Unrecognized commands/gestures

- **Prompt:** Some voice/gesture commands are not recognized or logged.
- **Solution:** Improved error handling and logging for all actions. Unrecognized commands/gestures are logged in the UI.
- **Status:** Fixed

---

## Issue 5: Documentation and screenshots

- **Prompt:** Need to document development process and add screenshots for each major step.
- **Solution:** Updated development-process.md and README.md with screenshots and step-by-step logs.
- **Status:** Fixed

---

## Open Issues

- Further improve gesture accuracy and add more gesture types.
- Enhance UI for better feedback and accessibility.
- Add more unit tests for edge cases and noisy input.
- Document troubleshooting for hardware/camera/microphone issues.
