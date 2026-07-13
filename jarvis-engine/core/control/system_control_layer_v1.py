class SystemControlLayerV1:

    def __init__(self):

        # =====================================================
        # GLOBAL RULES
        # =====================================================
        self.rules = {
            "max_loop_risk": 0.7,
            "block_keywords": ["delete_all", "self_destruct", "overwrite_system"],
            "max_failures": 3
        }

        self.failure_count = 0

    # =====================================================
    # MAIN GUARD FUNCTION
    # =====================================================
    def validate(self, brain_output, result=None):

        decision = brain_output.get("decision", "")
        request = brain_output.get("request", "")

        # =====================================================
        # 1. KEYWORD PROTECTION
        # =====================================================
        for word in self.rules["block_keywords"]:

            if word in request.lower():
                return {
                    "approved": False,
                    "reason": "dangerous_keyword"
                }

        # =====================================================
        # 2. FAILURE CONTROL
        # =====================================================
        if result and result.get("status") == "failed":

            self.failure_count += 1

            if self.failure_count >= self.rules["max_failures"]:

                return {
                    "approved": False,
                    "reason": "too_many_failures"
                }

        # reset if success
        if result and result.get("status") == "success":
            self.failure_count = 0

        # =====================================================
        # 3. RISK GATE (DEFAULT SAFE)
        # =====================================================
        risk = brain_output.get("risk", {}).get("score", 0)

        if risk > self.rules["max_loop_risk"]:

            return {
                "approved": False,
                "reason": "risk_too_high",
                "score": risk
            }

        # =====================================================
        # APPROVED
        # =====================================================
        return {
            "approved": True,
            "reason": "safe"
        }

    # =====================================================
    # DEBUG
    # =====================================================
    def debug(self):

        print("\n🛡 SYSTEM CONTROL LAYER V1")
        print("Rules:", self.rules)
        print("Failures:", self.failure_count)