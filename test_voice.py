import keyboard
from voice_handler import start_voice_mode, stop_voice_mode, is_listening, last_reply
from tts_handler import speak

def toggle_voice_mode():
    if is_listening():
        stop_voice_mode()
    else:
        start_voice_mode()

def read_aloud():
    if last_reply:
        speak(last_reply)
    else:
        speak("No reply available")

keyboard.add_hotkey('ctrl+shift+v', toggle_voice_mode)
keyboard.add_hotkey('ctrl+shift+r', read_aloud)

print("Voice Typing Test")
print("Press Ctrl+Shift+V to toggle voice mode")
print("Press Ctrl+Shift+R to read aloud last reply")

keyboard.wait()
