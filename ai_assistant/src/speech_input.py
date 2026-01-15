import os
import sys
import json
import queue
import threading
import vosk
import wave

class SpeechListener:
    def __init__(self, model_path="model", input_device=None):
        self.model_path = model_path
        self.model = None
        self.rec = None
        self.audio_queue = queue.Queue()
        self.is_listening = False

        # Check if model exists
        if not os.path.exists(self.model_path):
            print(f"Model not found at {self.model_path}. Please download it.")
            # In a real app we might auto-download here, but for now we expect it.
        else:
            try:
                vosk.SetLogLevel(-1) # Quiet
                self.model = vosk.Model(self.model_path)
            except Exception as e:
                print(f"Failed to load model: {e}")

    def start_listening(self, callback):
        """
        Starts listening. Since we don't have pyaudio, we'll simulate listening
        or expect a stream of bytes to be fed into `process_audio`.

        callback: function to call with recognized text.
        """
        self.is_listening = True
        # In a real scenario with pyaudio:
        # stream = pyaudio.PyAudio().open(...)
        # while True: data = stream.read(4000); ...

        # Since we are in a sandbox without mic, this method is a placeholder
        # for the architecture. The actual "listening" will happen via `process_audio`
        # or `simulate_input`.
        pass

    def process_audio(self, data):
        """
        Process raw audio data (PCM).
        """
        if not self.model:
            return None

        if self.rec is None:
             self.rec = vosk.KaldiRecognizer(self.model, 16000)

        if self.rec.AcceptWaveform(data):
            result = json.loads(self.rec.Result())
            return result.get('text', '')
        return None

    def process_file(self, filename):
        """
        Process a wav file.
        """
        if not self.model:
            return ""

        wf = wave.open(filename, "rb")
        if wf.getnchannels() != 1 or wf.getsampwidth() != 2 or wf.getcomptype() != "NONE":
            print("Audio file must be WAV format mono PCM.")
            return ""

        rec = vosk.KaldiRecognizer(self.model, wf.getframerate())

        results = []
        while True:
            data = wf.readframes(4000)
            if len(data) == 0:
                break
            if rec.AcceptWaveform(data):
                res = json.loads(rec.Result())
                if res['text']:
                    results.append(res['text'])

        final_res = json.loads(rec.FinalResult())
        if final_res['text']:
            results.append(final_res['text'])

        return " ".join(results)
