import unittest
import time
from src.brain import Brain
from src.speech_input import SpeechListener
import os

class TestAssistant(unittest.TestCase):

    def setUp(self):
        self.spoken_messages = []
        # Mock callback
        self.brain = Brain(speaker_callback=self.mock_speak)

    def mock_speak(self, text):
        self.spoken_messages.append(text)

    def tearDown(self):
        self.brain.stop()

    def test_brain_basic_commands(self):
        """Test basic time and hello commands"""
        response = self.brain.process_command("hello")
        self.assertEqual(response, "Hello! How can I help you?")

        response = self.brain.process_command("what is the time")
        self.assertIn("The time is", response)

        response = self.brain.process_command("what is the date")
        self.assertIn("Today is", response)

    def test_brain_app_launch(self):
        """Test simulated app launch"""
        response = self.brain.process_command("open browser")
        self.assertEqual(response, "Opening browser...")

    def test_brain_reminder(self):
        """Test reminder logic"""
        # Remind in 1 second
        response = self.brain.process_command("remind me in 1 seconds to test")
        self.assertIn("Okay, I will remind you", response)
        self.assertEqual(len(self.brain.reminders), 1)
        self.assertEqual(self.brain.reminders[0]['task'], "test")

        # Wait for it to expire
        time.sleep(2.5)

        # Check that it fired
        self.assertEqual(len(self.brain.reminders), 0)
        self.assertIn("Reminder: test", self.spoken_messages)

    def test_speech_input_model_loading(self):
        """Test that Vosk model loads if present"""
        model_path = os.path.join("ai_assistant", "models", "vosk-model-small-en-us-0.15")
        if os.path.exists(model_path):
            listener = SpeechListener(model_path=model_path)
            self.assertIsNotNone(listener.model, "Model should be loaded")
        else:
            print("Skipping model load test as model is not downloaded in this context yet or path is wrong.")

if __name__ == '__main__':
    unittest.main()
