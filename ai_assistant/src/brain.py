import datetime
import threading
import time
import re

class Brain:
    def __init__(self, speaker_callback=None):
        self.reminders = []
        self.running = True
        self.speaker_callback = speaker_callback
        self.automation_thread = threading.Thread(target=self._automation_loop, daemon=True)
        self.automation_thread.start()

    def process_command(self, text):
        """
        Process the text command and return a response string.
        """
        text = text.lower().strip()

        if not text:
            return None

        # Basic Queries
        if "time" in text:
            now = datetime.datetime.now()
            return f"The time is {now.strftime('%I:%M %p')}"

        elif "date" in text:
            now = datetime.datetime.now()
            return f"Today is {now.strftime('%A, %B %d, %Y')}"

        elif "hello" in text or "hi" in text:
            return "Hello! How can I help you?"

        # Simulated App Launch
        elif "open" in text:
            app_name = text.replace("open", "").strip()
            return f"Opening {app_name}..."

        # Automation / Reminder (Simple regex: "remind me in X seconds to Y")
        elif "remind me" in text:
            match = re.search(r"remind me in (\d+) seconds? to (.+)", text)
            if match:
                seconds = int(match.group(1))
                task = match.group(2)
                self.add_reminder(seconds, task)
                return f"Okay, I will remind you to {task} in {seconds} seconds."
            else:
                return "I couldn't understand the reminder format. Try saying 'remind me in 5 seconds to check the oven'."

        # Fallback
        return "I'm not sure how to help with that yet."

    def add_reminder(self, seconds, task):
        due_time = time.time() + seconds
        self.reminders.append({"due": due_time, "task": task})

    def _automation_loop(self):
        """
        Background thread to check for reminders.
        """
        while self.running:
            now = time.time()
            remaining_reminders = []
            for rem in self.reminders:
                if now >= rem["due"]:
                    message = f"Reminder: {rem['task']}"
                    if self.speaker_callback:
                        self.speaker_callback(message)
                    else:
                        print(f"\n[ALERT]: {message}\n")
                else:
                    remaining_reminders.append(rem)
            self.reminders = remaining_reminders
            time.sleep(1)

    def stop(self):
        self.running = False
