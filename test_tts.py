from tts_handler import init_tts, speak, shutdown_tts

def main():
    print("TTS Test — initializing...")
    init_tts()
    print("Speaking short phrase...")
    speak("Hello Naresh. This is J A R R Y speaking.", non_blocking=False)
    print("Speaking longer phrase...")
    speak("Jarry is now online. He can hear, think and speak. This is a demonstration of text to speech.", non_blocking=False)
    print("TTS test completed.")
    shutdown_tts()

if __name__ == "__main__":
    main()
