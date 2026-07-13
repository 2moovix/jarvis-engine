class AdaptiveBrainV6:

    def __init__(self, memory_graph):
        self.memory = memory_graph

    def decide(self, input_data):

        history = self.memory.get_all_nodes() if self.memory else []

        scores = {
            "instagram": 0,
            "github": 0,
            "obsidian": 0,
            "code": 0
        }

        for h in history:

            text = str(h).lower()

            for k in scores:

                if k in text:
                    scores[k] += 1

                if "success" in text:
                    scores[k] += 0.2

                if "failed" in text:
                    scores[k] -= 0.3

        best = max(scores, key=scores.get)

        return {
            "decision": best,
            "confidence": min(1.0, max(0.1, scores[best] / 10))
        }