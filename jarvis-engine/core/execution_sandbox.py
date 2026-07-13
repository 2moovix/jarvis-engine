import copy


class ExecutionSandbox:

    def __init__(self):

        self.risk_keywords = [
            "delete",
            "rm -rf",
            "overwrite",
            "drop",
            "force push",
            "reset --hard"
        ]

    # =====================================================
    # MAIN SIMULATION
    # =====================================================
    def simulate(self, plan: list, context: dict):

        print("\n🧪 SANDBOX → simulating execution")

        simulation = {
            "risk_score": 0,
            "warnings": [],
            "safe_plan": True,
            "modified_plan": copy.deepcopy(plan)
        }

        for step in plan:

            risk = self._analyze_step(step)

            simulation["risk_score"] += risk["score"]

            if risk["score"] > 5:

                simulation["warnings"].append({
                    "step": step,
                    "risk": risk["reason"]
                })

                simulation["safe_plan"] = False

            # auto modify dangerous steps
            if risk["score"] > 7:

                simulation["modified_plan"].remove(step)

        # FINAL SCORE NORMALIZATION
        simulation["risk_score"] = min(100, simulation["risk_score"])

        simulation["decision"] = self._final_decision(simulation)

        print(f"📊 Risk score: {simulation['risk_score']}")
        print(f"⚖️ Decision: {simulation['decision']}")

        return simulation

    # =====================================================
    # RISK ANALYSIS
    # =====================================================
    def _analyze_step(self, step: str):

        step_lower = step.lower()

        score = 0
        reason = "safe"

        for keyword in self.risk_keywords:

            if keyword in step_lower:

                score += 10
                reason = f"contains risky keyword: {keyword}"

        if "commit" in step_lower:
            score += 2

        if "patch" in step_lower:
            score += 1

        return {
            "score": score,
            "reason": reason
        }

    # =====================================================
    # DECISION ENGINE
    # =====================================================
    def _final_decision(self, simulation):

        if simulation["risk_score"] > 20:
            return "BLOCK"

        if simulation["risk_score"] > 10:
            return "WARN"

        return "ALLOW"