class MultiAgentSystemV1:

    def __init__(self, memory_graph):

        self.memory_graph = memory_graph

    # =====================================================
    # MAIN EXECUTION
    # =====================================================
    def run(self, brain_output: dict):

        print("\n🤖 MULTI-AGENT SYSTEM V1")

        task = brain_output.get("task", "unknown")

        votes = [
            {"agent": "brain", "vote": {"plan": "understand_request", "confidence": 0.9}},
            {"agent": "planner", "vote": {"plan": "create_execution_plan", "confidence": 0.85}},
            {"agent": "risk", "vote": {"plan": "safe_execute", "confidence": 0.8}},
            {"agent": "code", "vote": {"plan": "execute_code", "confidence": 0.88}},
            {"agent": "memory", "vote": {"plan": "retrieve_context", "confidence": 0.92}},
        ]

        # simple selection logic
        best = max(votes, key=lambda x: x["vote"]["confidence"])

        result = {
            "selected_plan": best["vote"]["plan"],
            "scores": {v["vote"]["plan"]: v["vote"]["confidence"] for v in votes},
            "raw_votes": votes
        }

        return result