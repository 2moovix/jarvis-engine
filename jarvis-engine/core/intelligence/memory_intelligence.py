class MemoryIntelligence:

    def __init__(self, memory_manager):
        self.memory = memory_manager

    def find_similar_tasks(self, request: str):

        history = self.memory.load_memory()
        request = request.lower()

        matches = []

        for item in history:
            data = str(item.get("data", "")).lower()

            if any(word in data for word in request.split()):
                matches.append(item)

        return matches[-5:]

    def detect_pattern(self, request: str):

        similar = self.find_similar_tasks(request)

        if len(similar) > 3:
            return {
                "pattern": "frequent_task",
                "confidence": 0.8
            }

        return {
            "pattern": "new_task",
            "confidence": 0.3
        }