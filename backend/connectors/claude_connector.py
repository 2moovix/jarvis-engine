from .base_connector import BaseConnector


class ClaudeConnector(BaseConnector):

    def __init__(self):
        super().__init__("Claude")

    def connect(self):
        print("Connexion à Claude...")

    def execute(self, task):
        print(f"[CLAUDE] {task.title}")

        return f"Claude a traité : {task.title}"