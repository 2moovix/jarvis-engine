from abc import ABC, abstractmethod


class BaseConnector(ABC):

    def __init__(self, name: str):
        self.name = name
        self.connected = False

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def status(self):
        pass

    @abstractmethod
    def sync(self):
        pass

    @abstractmethod
    def search(self, query: str):
        pass

    @abstractmethod
    def analyze(self, data):
        pass