class MultiAgentSystemV2:

    def __init__(self, memory_graph=None):

        self.graph = memory_graph

        self.agents = {
            "brain": self._brain,
            "planner": self._planner,
            "risk": self._risk,
            "code": self._code,
            "memory": self._memory
        }

    def run(self, task: dict):

        print("\n🤖 MULTI-AGENT V2 RUNNING")

        votes = []

        for name, agent in self.agents.items():

            vote = agent(task)

            votes.append({
                "agent": name,
                "vote": vote
            })

        decision = self._consensus(votes)

        if self.graph:
            self.graph.add_node("multi_agent_v2", {
                "task": task,
                "votes": votes,
                "decision": decision
            })

        return decision

    # =========================
    # CONSENSUS ENGINE
    # =========================
    def _consensus(self, votes):

        scores = {}

        for v in votes:

            plan = v["vote"]["plan"]
            conf = v["vote"]["confidence"]

            scores[plan] = scores.get(plan, 0) + conf

        best = max(scores, key=scores.get)

        return {
            "selected_plan": best,
            "scores": scores,
            "raw_votes": votes
        }

    # =========================
    # AGENTS
    # =========================
    def _brain(self, task):
        return {"plan": "understand", "confidence": 0.9}

    def _planner(self, task):
        return {"plan": "plan_execution", "confidence": 0.85}

    def _risk(self, task):
        return {"plan": "safe_execute", "confidence": 0.8}

    def _code(self, task):
        return {"plan": "execute_code", "confidence": 0.88}

    def _memory(self, task):
        return {"plan": "retrieve_memory", "confidence": 0.92}