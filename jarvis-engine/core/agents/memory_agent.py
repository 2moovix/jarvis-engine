class MemoryAgent:

    def __init__(self, graph):
        self.graph = graph

    def act(self, input_data):

        return {
            "plan": "retrieve_context",
            "confidence": 0.92
        }