import pyttsx3
import threading

class SpeechSpeaker:
    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            # Set properties (optional)
            self.engine.setProperty('rate', 150)    # Speed percent (can go over 100)
            self.engine.setProperty('volume', 1.0)  # Volume 0-1
        except Exception as e:
            print(f"Failed to initialize TTS engine: {e}")
            self.engine = None

    def speak(self, text):
        """
        Speaks the text.
        """
        if self.engine:
            try:
                # pyttsx3 runAndWait blocks, so we might want to run it in a thread
                # or just block for simplicity in a command-response loop.
                # For this prototype, blocking is safer to ensure it finishes speaking.
                print(f"[Assistant]: {text}")
                self.engine.say(text)
                self.engine.runAndWait()
            except OSError as e:
                # Often happens in headless environments without audio drivers
                print(f"[Assistant (Text-Only Mode)]: {text}")
                print(f"(Audio output failed: {e})")
        else:
            print(f"[Assistant (Text-Only Mode)]: {text}")

if __name__ == "__main__":
    s = SpeechSpeaker()
    s.speak("Hello, I am your offline assistant.")
