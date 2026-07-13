import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.1"


SYSTEM_PROMPT = """
Tu es Jarvis.

Tu parles toujours en français.

Tu es :
- intelligent
- calme
- naturel
- orienté business
- orienté efficacité

Tu termines toujours tes phrases.

Tu évites les listes inutiles.

Tu réponds comme un véritable assistant personnel.
"""


def ask(prompt: str, memory: str = "") -> str:

    full_prompt = f"""
{SYSTEM_PROMPT}

Mémoire :

{memory}

Utilisateur :

{prompt}

Jarvis :
"""

    try:

        r = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": full_prompt,
                "stream": False
            },
            timeout=120
        )

        r.raise_for_status()

        data = r.json()

        return data.get("response", "").strip()

    except Exception as e:

        return f"Erreur Ollama : {e}"