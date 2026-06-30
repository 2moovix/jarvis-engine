import os
import json
from datetime import datetime
from config.settings import settings


class MemoryManager:

    def __init__(self):

        self.memory_file = os.path.join(settings.MEMORY_PATH, "memory.json")
        os.makedirs(settings.MEMORY_PATH, exist_ok=True)

        # init file if not exists
        if not os.path.exists(self.memory_file):
            with open(self.memory_file, "w", encoding="utf-8") as f:
                json.dump([], f)

    # -------------------------
    def save_event(self, event: dict):

        memory = self.load_memory()

        event["timestamp"] = datetime.now().isoformat()

        memory.append(event)

        with open(self.memory_file, "w", encoding="utf-8") as f:
            json.dump(memory, f, indent=2)

    # -------------------------
    def load_memory(self):

        if not os.path.exists(self.memory_file):
            return []

        with open(self.memory_file, "r", encoding="utf-8") as f:
            return json.load(f)

    # -------------------------
    def search_memory(self, keyword: str):

        memory = self.load_memory()

        return [
            m for m in memory
            if keyword.lower() in str(m).lower()
        ]