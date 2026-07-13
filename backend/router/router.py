from backend.planner.task import Task

from backend.connectors.ollama_connector import OllamaConnector
from backend.connectors.claude_connector import ClaudeConnector


class Router:

    def __init__(self):

        self.ollama = OllamaConnector()
        self.claude = ClaudeConnector()

        self.routes = {
            "conversation": self.ollama,
            "general": self.ollama,

            "business": self.ollama,

            "architecture": self.claude,
            "backend": self.claude,
            "frontend": self.claude,
            "debug": self.claude,
            "review": self.claude,

            "roadmap": self.ollama
        }

    def get_connector(self, task: Task):
        return self.routes.get(task.category, self.ollama)

    def execute(self, task: Task):
        connector = self.get_connector(task)
        return connector.execute(task)