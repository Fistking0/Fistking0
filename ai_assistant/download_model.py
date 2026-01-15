import os
import requests
import zipfile
import sys

MODEL_URL = "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip"
MODEL_DIR = "ai_assistant/models"
MODEL_PATH = os.path.join(MODEL_DIR, "vosk-model-small-en-us-0.15")

def download_model():
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    if os.path.exists(MODEL_PATH):
        print("Model already exists.")
        return

    print(f"Downloading model from {MODEL_URL}...")
    try:
        response = requests.get(MODEL_URL, stream=True)
        response.raise_for_status()

        zip_path = os.path.join(MODEL_DIR, "model.zip")
        with open(zip_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)

        print("Extracting model...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(MODEL_DIR)

        os.remove(zip_path)
        print("Model downloaded and extracted.")

    except Exception as e:
        print(f"Failed to download model: {e}")

if __name__ == "__main__":
    download_model()
