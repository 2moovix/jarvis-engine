import traceback


class ExecutionSandboxV2:

    def __init__(self, memory_graph=None):

        self.graph = memory_graph
        self.blocked_actions = []

    # =====================================================
    # MAIN VALIDATION ENTRY
    # =====================================================
    def validate(self, action_context: dict):

        action = action_context.get("action", "")
        request = action_context.get("request", "")

        print(f"\n🛡️ SANDBOX V2 → Validating: {action}")

        risk = self._risk_score(action, request)

        decision = self._decide(risk)

        log = {
            "action": action,
            "request": request,
            "risk": risk,
            "decision": decision
        }

        if self.graph:
            self.graph.add_node("sandbox_check", log)

        return {
            "approved": decision == "ALLOW",
            "risk": risk,
            "decision": decision
        }

    # =====================================================
    # RISK ENGINE
    # =====================================================
    def _risk_score(self, action, request):

        score = 0.2

        dangerous_keywords = [
            "delete", "remove", "drop", "overwrite",
            "format", "reset", "wipe"
        ]

        for word in dangerous_keywords:
            if word in action.lower():
                score += 0.3

        if "system" in request.lower():
            score += 0.2

        if "file" in action.lower():
            score += 0.1

        return min(score, 1.0)

    # =====================================================
    # DECISION ENGINE
    # =====================================================
    def _decide(self, risk):

        if risk >= 0.7:
            return "BLOCK"

        if risk >= 0.4:
            return "REVIEW"

        return "ALLOW"