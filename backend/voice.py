import speech_recognition as sr


class VoiceEngine:
    def __init__(self, lang="fr-FR"):
        self.lang = lang
        self.r = sr.Recognizer()
        self.mic = sr.Microphone()

        # ⚡ stabilité max
        self.r.dynamic_energy_threshold = True
        self.r.energy_threshold = 300
        self.r.pause_threshold = 0.8
        self.r.non_speaking_duration = 0.5

    def listen(self):
        with self.mic as source:
            print("\n🎤 Parle maintenant...")

            # 🔥 important : calibration plus longue = meilleur résultat
            self.r.adjust_for_ambient_noise(source, duration=1)

            try:
                audio = self.r.listen(
                    source,
                    timeout=12,
                    phrase_time_limit=12
                )
            except:
                return ""

        try:
            text = self.r.recognize_google(audio, language=self.lang)
            print("🎧 Tu:", text)
            return text.lower()

        except sr.UnknownValueError:
            print("❌ Je n’ai pas compris")
            return ""

        except:
            print("❌ erreur micro")
            return ""