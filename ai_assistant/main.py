import os
import sys
import time
import argparse
from src.speech_input import SpeechListener
from src.speech_output import SpeechSpeaker
from src.brain import Brain

# Path to the downloaded model
MODEL_PATH = os.path.join("ai_assistant", "models", "vosk-model-small-en-us-0.15")

def main():
    parser = argparse.ArgumentParser(description="Offline AI Assistant")
    parser.add_argument("--text-mode", action="store_true", help="Run in text-only mode (no audio input/output)")
    args = parser.parse_args()

    print("Initializing AI Assistant...")

    # Initialize components
    speaker = SpeechSpeaker()
    brain = Brain(speaker_callback=speaker.speak)

    if not args.text_mode:
        listener = SpeechListener(model_path=MODEL_PATH)
    else:
        listener = None
        print("Running in Text Mode. Type commands and press Enter.")

    speaker.speak("System ready. How can I help you?")

    try:
        while True:
            command = ""
            if args.text_mode:
                try:
                    command = input("You: ")
                except EOFError:
                    break
            else:
                # In a real scenario with PyAudio, we would be pulling audio from the stream here
                # and feeding it to listener.process_audio(data).
                # Since we are in a sandbox without a mic, the "Audio Mode" is largely theoretical
                # unless we feed it a file.
                # So we will default to asking for text input even in 'audio' setup for this demo,
                # or we can simulate a loop.
                print("Microphone input not available in sandbox. Falling back to text input for demonstration.")
                try:
                    command = input("You (Simulated Voice): ")
                except EOFError:
                    break

            if command.lower() in ["exit", "quit", "bye"]:
                speaker.speak("Goodbye!")
                break

            response = brain.process_command(command)
            if response:
                speaker.speak(response)

    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        brain.stop()

if __name__ == "__main__":
    main()
