import requests

from backend.voice_engine import VoiceEngine
from backend.voice_out import speak
from backend.memory.memory import get_fact, set_fact


# =========================
# 🧠 AI CORE
# =========================
def ask_ai(text, name, project_context):

    prompt = f"""
Tu es Jarvis, assistant IA ultra intelligent niveau CTO startup.

Utilisateur: {name}

Projet principal: Volario (application fitness / musculation)

Contexte projet:
{project_context}

Message utilisateur:
{text}

Règles :
- réponds en français naturel
- sois direct, utile, pas trop long
- si Volario est mentionné : pense business + features + UX + croissance
- adopte un mindset entrepreneur (argent, produit, efficacité)
"""

    try:
        r = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.1",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        data = r.json().get("response", "")
        return data.strip()

    except Exception as e:
        return "Erreur IA: " + str(e)


# =========================
# 🧠 MAIN BRAIN LOOP
# =========================
def main():

    print("\n🧠 JARVIS CTO BRAIN V4")
    print("=================================\n")

    voice = VoiceEngine()

    name = get_fact("name") or "utilisateur"
    project_context = get_fact("project_volario")

    if not project_context:
        project_context = "Volario est une application fitness/musculation en développement."
        set_fact("project_volario", project_context)

    speak("Système activé.")

    while True:

        text = voice.listen()

        if not text:
            continue

        text = text.strip()
        text_low = text.lower()

        print("\n🎧 Tu:", text)

        # =========================
        # ⛔ STOP SYSTEM
        # =========================
        if text_low in ["stop", "exit", "quit", "arrete"]:
            speak("Arrêt du système.")
            break

        # =========================
        # 🧠 NAME MEMORY
        # =========================
        if "je m'appelle" in text_low:
            name = text_low.replace("je m'appelle", "").strip()
            set_fact("name", name)
            speak(f"OK {name}, je m'en souviens.")
            continue

        # =========================
        # 🧠 WAKE WORD
        # =========================
        if "jarvis" in text_low:
            speak(f"Oui {name}.")
            continue

        # =========================
        # 🧠 CTO MODE DETECTION
        # =========================
        if any(x in text_low for x in ["volario", "muscu", "fitness"]):
            print("\n🧠 CTO MODE ACTIVE")

        # =========================
        # 🧠 LOAD MEMORY UPDATE
        # =========================
        name = get_fact("name") or name
        project_context = get_fact("project_volario") or project_context

        # =========================
        # 🤖 AI RESPONSE
        # =========================
        response = ask_ai(text, name, project_context)

        if not response:
            response = "Je n'ai pas compris."

        print("\n💬", response)

        # =========================
        # 🔊 VOICE OUTPUT (SAFE)
        # =========================
        speak(response)


if __name__ == "__main__":
    main()