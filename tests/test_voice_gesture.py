import unittest
from unittest.mock import patch, MagicMock
from src.vakgest_ui import VakGestUI

from PySide6.QtWidgets import QApplication

class TestVakGest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.qt_app = QApplication([])

    def setUp(self):
        self.app = VakGestUI()

    def test_handle_voice_command_notepad(self):
        with patch('subprocess.Popen') as mock_popen:
            self.app.handle_voice_command('open notepad')
            mock_popen.assert_called_with(['notepad.exe'])

    def test_handle_voice_command_browser(self):
        with patch('webbrowser.open') as mock_web:
            self.app.handle_voice_command('open browser')
            mock_web.assert_called_with('https://www.google.com')

    def test_handle_voice_command_close_window(self):
        with patch('pygetwindow.getActiveWindow', return_value=MagicMock(close=MagicMock())) as mock_win:
            self.app.handle_voice_command('close window')
            mock_win.return_value.close.assert_called_once()

    def test_handle_voice_command_unrecognized(self):
        with patch.object(self.app, 'log') as mock_log:
            self.app.handle_voice_command('foobar')
            mock_log.assert_any_call('[Voice] Unrecognized command: foobar')

    def test_detect_gesture_fist(self):
        # Simulate hand_landmarks for Fist (all fingers down, palm vertical)
        class DummyLandmark:
            def __init__(self, x, y):
                self.x = x
                self.y = y
        # thumb tip close to palm, other fingers down, palm vertical
        landmarks = [DummyLandmark(0.5, 0.5) for _ in range(21)]
        landmarks[4].x = 0.5  # thumb tip
        landmarks[3].x = 0.5  # thumb ip
        for i in [8, 12, 16, 20]:
            landmarks[i].y = 0.6  # tips below pip
            landmarks[i-2].y = 0.5
        landmarks[0].y = 0.5
        landmarks[9].y = 0.4  # palm vertical
        class DummyHand:
            landmark = landmarks
        self.app.gesture_history = [0]*12
        gesture = self.app.detect_gesture(DummyHand())
        self.assertEqual(gesture, 'Fist (Control Mouse)')

if __name__ == '__main__':
    unittest.main()
