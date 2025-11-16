import threading
import queue
import sounddevice as sd
from vosk import Model, KaldiRecognizer
import json
import os
from gemini_handler import get_gemini_response
from tts_handler import speak
from command_parser import parse_command
import action_engine

# Global variables
listening = False
model_path = "models/vosk-model-small-en-in-0.4"
model = Model(model_path)
recognizer = KaldiRecognizer(model, 16000)
audio_queue = queue.Queue()
last_reply = ""

# Config
SPEAK_REPLY = os.getenv('SPEAK_REPLY', 'True').lower() == 'true'

def audio_callback(indata, frames, time, status):
    if status:
        print(status, flush=True)
    audio_queue.put(bytes(indata))

def listen_continuous():
    global listening
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16',
                           channels=1, callback=audio_callback):
        while listening:
            data = audio_queue.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                if text:
                    print(f"You said: {text}")
                    # Parse command first
                    action, params = parse_command(text)
                    if action != "unknown":
                        # Execute action
                        try:
                            func = getattr(action_engine, action)
                            func(**params)
                            speak("Done")
                        except Exception as e:
                            print(f"Error executing action: {e}")
                            speak("Error executing action")
                    else:
                        # Send to Gemini
                        try:
                            response = get_gemini_response(text)
                            global last_reply
                            last_reply = response
                            print(f"JARRY: {response}")
                            if SPEAK_REPLY:
                                speak(response)
                        except Exception as e:
                            print(f"Error getting response: {e}")

def start_voice_mode():
    global listening
    if not listening:
        listening = True
        thread = threading.Thread(target=listen_continuous, daemon=True)
        thread.start()
        print("Voice mode ON")

def stop_voice_mode():
    global listening
    listening = False
    print("Voice mode OFF")

def is_listening():
    return listening
