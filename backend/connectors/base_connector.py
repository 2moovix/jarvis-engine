from abc import ABC, abstractmethod


class BaseConnector(ABC):

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def connect(self):
        """Initialise le connecteur."""
        pass

    @abstractmethod
    def execute(self, task):
        """Exécute une tâche."""
        pass

    def status(self):
        return {
            "name": self.name,
            "ready": True
        }