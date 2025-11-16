import threading
import pyttsx3
import os
from pathlib import Path

_engine = None
_engine_lock = threading.Lock()
_default_rate = 170
_default_volume = 1.0
_default_voice_id = None

def init_tts():
    """
    Initialize pyttsx3 engine and set defaults.
    Safe to call multiple times.
    """
    global _engine, _default_voice_id
    with _engine_lock:
        if _engine is None:
            _engine = pyttsx3.init()
            # apply defaults
            try:
                _engine.setProperty("rate", _default_rate)
                _engine.setProperty("volume", _default_volume)
                # choose a voice: prefer en-IN or en-GB, else default
                voices = _engine.getProperty("voices")
                choose = None
                for v in voices:
                    lname = getattr(v, "name", "") or ""
                    lid = getattr(v, "id", "") or ""
                    lang = getattr(v, "languages", None) or []
                    # check name/id for indian or british
                    if "en_IN" in str(lang) or "en_IN" in lname or "India" in lname or "English (India)" in lname:
                        choose = v.id
                        break
                    if "en_GB" in str(lang) or "UK" in lname or "British" in lname:
                        choose = v.id
                if choose is None and voices:
                    choose = voices[0].id
                _default_voice_id = choose
                if _default_voice_id:
                    _engine.setProperty("voice", _default_voice_id)
            except Exception:
                # best-effort only
                pass

def _speak_blocking(text):
    """Internal: blocking speak."""
    global _engine
    if _engine is None:
        init_tts()
    try:
        _engine.say(text)
        _engine.runAndWait()
    except Exception as e:
        print("TTS error:", e)

def speak(text, non_blocking=True):
    """
    Speak text out loud.
    If non_blocking=True, start a background thread to speak.
    """
    if non_blocking:
        t = threading.Thread(target=_speak_blocking, args=(text,), daemon=True)
        t.start()
    else:
        _speak_blocking(text)

def set_rate(rate: int):
    global _engine
    if _engine is None:
        init_tts()
    _engine.setProperty("rate", int(rate))

def set_volume(volume: float):
    global _engine
    if _engine is None:
        init_tts()
    _engine.setProperty("volume", float(volume))

def set_voice(voice_id: str):
    global _engine
    if _engine is None:
        init_tts()
    _engine.setProperty("voice", voice_id)

def get_voices():
    if _engine is None:
        init_tts()
    vs = _engine.getProperty("voices")
    out = []
    for v in vs:
        out.append((getattr(v, "id", ""), getattr(v, "name", ""), getattr(v, "languages", None)))
    return out

def shutdown_tts():
    global _engine
    with _engine_lock:
        if _engine is not None:
            try:
                _engine.stop()
            except Exception:
                pass
            _engine = None
