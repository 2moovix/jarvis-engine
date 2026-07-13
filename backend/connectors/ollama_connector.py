import requests


class OllamaConnector:

    def __init__(self):

        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3.1"

    # ----------------------------
    # STANDARD EXECUTION (TASK)
    # ----------------------------
    def execute(self, task):

        prompt = f"""
Tu es Jarvis, un assistant IA CTO.

Titre: {task.title}
Description: {task.description}
Catégorie: {task.category}

Réponds de façon utile et concise.
"""

        return self._call(prompt)

    # ----------------------------
    # SIMPLE FALLBACK (RAW INPUT)
    # ----------------------------
    def execute_simple(self, text: str):

        return self._call(text)

    # ----------------------------
    # CORE CALL
    # ----------------------------
    def _call(self, prompt: str):

        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }

            response = requests.post(self.url, json=payload)

            return response.json().get("response", "Erreur Ollama")

        except Exception as e:
            return f"[Ollama Error] {str(e)}"

    # ----------------------------
    # STATUS
    # ----------------------------
    def status(self):

        return {
            "name": "Ollama",
            "model": self.model,
            "ready": True
        }