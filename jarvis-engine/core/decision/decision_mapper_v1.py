class DecisionMapperV1:

    def __init__(self, registry):

        self.registry = registry

        # =====================================================
        # DEFAULT MAPPING TABLE
        # =====================================================
        self.map = {
            "conversation": "safe_execute",
            "safe_execute": "safe_execute",
            "github": "github",
            "scan_project": "github",
            "instagram": "instagram",
            "reels_analysis": "instagram",
            "memory": "memory",
            "default": "safe_execute"
        }

    # =====================================================
    # MAIN RESOLUTION FUNCTION
    # =====================================================
    def resolve(self, decision: str):

        if not decision:
            return "safe_execute"

        # normalize
        decision = decision.lower()

        # direct mapping
        connector_name = self.map.get(decision, self.map["default"])

        # verify connector exists
        connector = self.registry.get(connector_name)

        if connector:
            return connector_name

        # fallback safety
        print(f"⚠️ Mapper fallback → {decision} → safe_execute")
        return "safe_execute"

    # =====================================================
    # DEBUG
    # =====================================================
    def debug(self):

        print("\n🧠 DECISION MAPPER V1")

        for k, v in self.map.items():
            print(f" - {k} → {v}")