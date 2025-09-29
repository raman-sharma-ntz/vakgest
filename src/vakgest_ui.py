import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton, QHBoxLayout
from PySide6.QtCore import Qt


# Voice recognition imports
import threading
import speech_recognition as sr
import subprocess

try:
	import keyboard
	KEYBOARD_AVAILABLE = True
except ImportError:
	KEYBOARD_AVAILABLE = False
	print("[ERROR] 'keyboard' module not found. Install with 'pip install keyboard' for gesture-based window actions.")
	
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QTextEdit, QPushButton, QHBoxLayout
from PySide6.QtCore import Qt

# Voice recognition imports
import threading
import speech_recognition as sr
import subprocess

class VakGestUI(QMainWindow):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("VākGest")
		self.setGeometry(100, 100, 600, 400)
		self.status_label = QLabel("Status: Idle")
		self.status_label.setAlignment(Qt.AlignLeft)
		self.log_area = QTextEdit()
		self.log_area.setReadOnly(True)
		self.log_area.setPlaceholderText("Log: Recognized commands, gestures, actions...")

		# Toggle buttons for voice and gesture
		self.listen_btn = QPushButton("Start Listening")
		self.listen_btn.setCheckable(True)
		self.gesture_btn = QPushButton("Start Gesture Recognition")
		self.gesture_btn.setCheckable(True)

		controls_layout = QHBoxLayout()
		controls_layout.addWidget(self.listen_btn)
		controls_layout.addWidget(self.gesture_btn)

		main_layout = QVBoxLayout()
		main_layout.addWidget(self.status_label)
		main_layout.addLayout(controls_layout)
		main_layout.addWidget(self.log_area)

		central_widget = QWidget()
		central_widget.setLayout(main_layout)
		self.setCentralWidget(central_widget)

		# Voice recognition state
		self.voice_active = False
		self.voice_thread = None

		# Gesture recognition state
		self.gesture_active = False
		self.gesture_thread = None

		# Connect buttons
		self.listen_btn.clicked.connect(self.toggle_voice_recognition)
		self.gesture_btn.clicked.connect(self.toggle_gesture_recognition)

	def set_status(self, status: str):
		self.status_label.setText(f"Status: {status}")

	def log(self, message: str):
		self.log_area.append(message)
		self.log_area.verticalScrollBar().setValue(self.log_area.verticalScrollBar().maximum())

	def toggle_voice_recognition(self):
		if self.listen_btn.isChecked():
			self.listen_btn.setText("Stop Listening")
			self.set_status("Listening")
			self.log("[Voice] Listening started.")
			self.voice_active = True
			self.voice_thread = threading.Thread(target=self.run_voice_recognition, daemon=True)
			self.voice_thread.start()
		else:
			self.listen_btn.setText("Start Listening")
			self.set_status("Idle")
			self.log("[Voice] Listening stopped.")
			self.voice_active = False

	def toggle_gesture_recognition(self):
		if self.gesture_btn.isChecked():
			self.gesture_btn.setText("Stop Gesture Recognition")
			self.set_status("Processing Gestures")
			self.log("[Gesture] Gesture recognition started.")
			self.gesture_active = True
			self.run_gesture_recognition()
		else:
			self.gesture_btn.setText("Start Gesture Recognition")
			self.set_status("Idle")
			self.log("[Gesture] Gesture recognition stopped.")
			self.gesture_active = False
	def run_gesture_recognition(self):
		import pyautogui
		import cv2
		import mediapipe as mp
		import logging
		import time
		logging.getLogger('mediapipe').setLevel(logging.ERROR)
		mp_hands = mp.solutions.hands
		hands = mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.7)
		mp_draw = mp.solutions.drawing_utils
		cap = cv2.VideoCapture(0)
		if not cap.isOpened():
			self.log("[Gesture] ERROR: Webcam could not be opened.")
			self.set_status("Idle")
			return
		self.log("[Gesture] Webcam initialized.")
		last_gesture = None
		last_log_time = 0
		debounce_time = 0.7  # seconds
		mouse_control_active = False
		swipe_history = []
		swipe_threshold = 0.15
		swipe_cooldown = 1.0
		last_swipe_time = 0
		import pygetwindow as gw
		while self.gesture_active:
			ret, frame = cap.read()
			if not ret:
				continue
			frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
			results = hands.process(frame_rgb)
			gesture = None
			hand_count = 0
			hand_positions = []
			if results.multi_hand_landmarks:
				for hand_landmarks in results.multi_hand_landmarks:
					hand_count += 1
					mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
					gesture = self.detect_gesture(hand_landmarks)
					wrist = hand_landmarks.landmark[0]
					hand_positions.append((wrist.x, wrist.y))
					now = time.time()
					# Mouse control for Fist (smooth movement)
					if gesture == "Fist (Control Mouse)":
						x = int(wrist.x * pyautogui.size().width)
						y = int(wrist.y * pyautogui.size().height)
						pyautogui.moveTo(x, y, duration=0.01)
						if not mouse_control_active:
							self.log(f"[Gesture] Mouse control started (Fist)")
							mouse_control_active = True
					else:
						if mouse_control_active:
							self.log(f"[Gesture] Mouse control stopped")
							mouse_control_active = False
					# Click actions
					if gesture == "One Finger (Fist Single Click)" and (now - last_log_time) > debounce_time:
						pyautogui.click()
						self.log(f"[Gesture] Single Click (Fist + One Finger)")
						last_log_time = now
					elif gesture == "Two Fingers (Fist Double Click)" and (now - last_log_time) > debounce_time:
						pyautogui.doubleClick()
						self.log(f"[Gesture] Double Click (Fist + Two Fingers)")
						last_log_time = now
					# Swipe detection (track wrist x position) - only for Open Palm
					if gesture == "Open Palm (Double Click)":
						wrist_x = wrist.x
						swipe_history.append(wrist_x)
						if len(swipe_history) > 15:
							swipe_history.pop(0)
						if len(swipe_history) == 15:
							delta = swipe_history[-1] - swipe_history[0]
							if abs(delta) > swipe_threshold and (now - last_swipe_time) > swipe_cooldown:
								import keyboard
								if delta > 0:
									self.log("[Gesture] Swipe Right (Alt+Tab)")
									keyboard.send('alt+tab')
								else:
									self.log("[Gesture] Swipe Left (Alt+Shift+Tab)")
									keyboard.send('alt+shift+tab')
								last_swipe_time = now
					# Log gesture change
					if gesture != last_gesture and (now - last_log_time) > debounce_time:
						self.log(f"[Gesture] Detected: {gesture}")
						last_gesture = gesture
			# Both hands down/up and swipe up/down for minimize/maximize only for Open Palm
			window_action_debounce = 1.0
			if not hasattr(self, 'last_window_action_time'):
				self.last_window_action_time = 0
			now = time.time()
			if gesture == "Open Palm (Double Click)":
				# Both hands down: minimize all windows
				if hand_count == 2 and all(y > 0.8 for x, y in hand_positions):
					if (now - self.last_window_action_time) > window_action_debounce:
						self.log("[Gesture] Both hands down: Minimize all windows")
						if KEYBOARD_AVAILABLE:
							try:
								keyboard.send('win+m')
							except Exception as e:
								self.log(f"[Gesture][ERROR] Keyboard action failed: {e}")
						else:
							self.log("[Gesture][ERROR] 'keyboard' module not available. Minimize action disabled.")
						self.last_window_action_time = now
				# Both hands up: maximize all windows
				if hand_count == 2 and all(y < 0.2 for x, y in hand_positions):
					if (now - self.last_window_action_time) > window_action_debounce:
						self.log("[Gesture] Both hands up: Maximize all windows")
						if KEYBOARD_AVAILABLE:
							try:
								keyboard.send('win+shift+m')
							except Exception as e:
								self.log(f"[Gesture][ERROR] Keyboard action failed: {e}")
						else:
							self.log("[Gesture][ERROR] 'keyboard' module not available. Maximize action disabled.")
						self.last_window_action_time = now
				# One hand swipe down: minimize active window
				if hand_count == 1 and hand_positions[0][1] > 0.8:
					if (now - self.last_window_action_time) > window_action_debounce:
						self.log("[Gesture] One hand down: Minimize active window")
						if KEYBOARD_AVAILABLE:
							try:
								keyboard.send('alt+space')
								time.sleep(0.1)
								keyboard.send('n')
							except Exception as e:
								self.log(f"[Gesture][ERROR] Keyboard action failed: {e}")
						else:
							self.log("[Gesture][ERROR] 'keyboard' module not available. Minimize action disabled.")
						self.last_window_action_time = now
				# One hand swipe up: maximize active window
				if hand_count == 1 and hand_positions[0][1] < 0.2:
					if (now - self.last_window_action_time) > window_action_debounce:
						self.log("[Gesture] One hand up: Maximize active window")
						if KEYBOARD_AVAILABLE:
							try:
								keyboard.send('alt+space')
								time.sleep(0.1)
								keyboard.send('x')
							except Exception as e:
								self.log(f"[Gesture][ERROR] Keyboard action failed: {e}")
						else:
							self.log("[Gesture][ERROR] 'keyboard' module not available. Maximize action disabled.")
						self.last_window_action_time = now
			cv2.imshow('VākGest - Gesture Recognition', frame)
			if cv2.waitKey(1) & 0xFF == ord('q'):
				self.gesture_active = False
				break
		cap.release()
		cv2.destroyAllWindows()
		self.set_status("Idle")
		self.log("[Gesture] Webcam stopped.")

	def detect_gesture(self, hand_landmarks):
		# Improved gesture detection: less sensitive, better for open palm and two fingers
		tip_ids = [4, 8, 12, 16, 20]
		landmarks = hand_landmarks.landmark
		fingers = []
		# Thumb: check if tip is away from palm
		if abs(landmarks[tip_ids[0]].x - landmarks[tip_ids[0] - 1].x) > 0.09:
			fingers.append(1)
		else:
			fingers.append(0)
		# Other fingers: check if tip is above pip joint (y axis)
		for i in range(1, 5):
			if landmarks[tip_ids[i]].y < landmarks[tip_ids[i] - 2].y - 0.045:
				fingers.append(1)
			else:
				fingers.append(0)
		total_fingers = sum(fingers)
		# Palm angle: check if hand is vertical (reduce false positives)
		palm_angle = abs(landmarks[0].y - landmarks[9].y)
		# Smoothing: require stable gesture for several frames
		if not hasattr(self, 'gesture_history'):
			self.gesture_history = []
		self.gesture_history.append(total_fingers)
		if len(self.gesture_history) > 12:
			self.gesture_history.pop(0)
		stable_fingers = max(set(self.gesture_history), key=self.gesture_history.count)
		# Debounce: only return gesture if palm is vertical enough
		if palm_angle > 0.07:
			if stable_fingers == 5:
				return "Open Palm (Double Click)"
			elif stable_fingers == 0:
				return "Fist (Control Mouse)"
			elif stable_fingers == 1:
				return "One Finger (Fist Single Click)"
			elif stable_fingers == 2:
				return "Two Fingers (Fist Double Click)"
		return None

	def run_voice_recognition(self):
		recognizer = sr.Recognizer()
		mic = sr.Microphone()
		self.log("[Voice] Microphone initialized.")
		MIN_ENERGY = 500  # Minimum energy to consider as speech, adjust as needed
		while self.voice_active:
			try:
				with mic as source:
					self.set_status("Listening")
					# Increase phrase_time_limit for more natural speech
					audio = recognizer.listen(source, timeout=8, phrase_time_limit=8)
				self.set_status("Processing")
				try:
					command = recognizer.recognize_google(audio)
					self.log(f"[Voice] Recognized: {command}")
					self.handle_voice_command(command)
				except sr.UnknownValueError:
					if hasattr(audio, 'get_raw_data'):
						raw = audio.get_raw_data()
						if raw and max(raw) > MIN_ENERGY:
							self.log("[Voice] Could not understand audio.")
				except sr.RequestError as e:
					self.log(f"[Voice] Recognition error: {e}")
			except sr.WaitTimeoutError:
				self.log("[Voice] No speech detected (timeout).")
			except Exception as e:
				self.log(f"[Voice] Error: {e}")
			finally:
				self.set_status("Listening")

	def handle_voice_command(self, command: str):
		import webbrowser
		import difflib
		import pygetwindow as gw
		from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
		import comtypes
		from ctypes import cast, POINTER
		cmd = command.lower()
		# Fuzzy command matching
		def match(cmd, keywords):
			for kw in keywords:
				if kw in cmd:
					return True
			# Fuzzy match
			close = difflib.get_close_matches(cmd, keywords, n=1, cutoff=0.6)
			return bool(close)

		def close_active_window():
			try:
				win = gw.getActiveWindow()
				if win:
					win.close()
					self.log("[System] Active window closed.")
				else:
					self.log("[System] No active window found.")
			except Exception as e:
				self.log(f"[System] Error closing window: {e}")

		def change_volume(up=True):
			try:
				devices = AudioUtilities.GetSpeakers()
				interface = devices.Activate(
					IAudioEndpointVolume._iid_, comtypes.CLSCTX_ALL, None)
				volume = cast(interface, POINTER(IAudioEndpointVolume))
				current = volume.GetMasterVolumeLevelScalar()
				step = 0.05
				if up:
					new_vol = min(1.0, current + step)
				else:
					new_vol = max(0.0, current - step)
				volume.SetMasterVolumeLevelScalar(new_vol, None)
				if up:
					self.log(f"[System] Volume increased to {int(new_vol*100)}%.")
				else:
					self.log(f"[System] Volume decreased to {int(new_vol*100)}%.")
			except Exception as e:
				self.log(f"[System] Error changing volume: {e}")

		if match(cmd, ["open notepad", "launch notepad", "start notepad"]):
			self.log("[Action] Launching Notepad.")
			subprocess.Popen(["notepad.exe"])
		elif match(cmd, ["open browser", "launch browser", "start browser", "open chrome", "open edge", "open firefox"]):
			self.log("[Action] Launching default browser.")
			webbrowser.open("https://www.google.com")
		elif match(cmd, ["close window", "exit window", "close active window"]):
			self.log("[Action] Closing active window.")
			close_active_window()
		elif any(x in cmd for x in ["volume down", "decrease volume", "lower volume", "volume decrease", "volume lower", "turn volume down"]):
			self.log("[Action] Decreasing volume.")
			change_volume(up=False)
		elif any(x in cmd for x in ["volume up", "increase volume", "raise volume", "volume increase", "volume raise", "turn volume up"]):
			self.log("[Action] Increasing volume.")
			change_volume(up=True)
		else:
			# Improved intent extraction for natural phrases
			if "notepad" in cmd and any(x in cmd for x in ["open", "launch", "start"]):
				self.log("[Action] Launching Notepad.")
				subprocess.Popen(["notepad.exe"])
			elif any(x in cmd for x in ["browser", "chrome", "firefox", "edge"]) and any(x in cmd for x in ["open", "launch", "start"]):
				self.log("[Action] Launching default browser.")
				webbrowser.open("https://www.google.com")
			elif "close" in cmd and "window" in cmd:
				self.log("[Action] Closing active window.")
				close_active_window()
			elif "volume" in cmd:
				# Check for decrease/raise intent
				if any(x in cmd for x in ["down", "decrease", "lower"]):
					self.log("[Action] Decreasing volume.")
					change_volume(up=False)
				elif any(x in cmd for x in ["up", "increase", "raise"]):
					self.log("[Action] Increasing volume.")
					change_volume(up=True)
				else:
					self.log(f"[Voice] Unrecognized volume command: {command}")
			else:
				self.log(f"[Voice] Unrecognized command: {command}")

def main():
	app = QApplication(sys.argv)
	window = VakGestUI()
	window.show()
	sys.exit(app.exec())

if __name__ == "__main__":
	main()
