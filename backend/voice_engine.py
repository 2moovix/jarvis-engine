import speech_recognition as sr

class VoiceEngine:
    def __init__(self):
        self.r = sr.Recognizer()
        self.mic = sr.Microphone()

        self.r.dynamic_energy_threshold = True
        self.r.pause_threshold = 0.8

    def listen(self):
        with self.mic as source:
            print("\n🎤 J'écoute...")
            self.r.adjust_for_ambient_noise(source, duration=0.4)

            try:
                audio = self.r.listen(source, timeout=10, phrase_time_limit=12)
                text = self.r.recognize_google(audio, language="fr-FR")
                print("🎧", text)
                return text.lower()

            except:
                return ""
