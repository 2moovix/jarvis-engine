class SafeExecutor:

    def __init__(self):
        self.mode = "safe"

    def run(self, action_engine, brain_output):

        risk = brain_output.get("risk", {}).get("level")

        # -----------------------------
        # HARD SAFETY RULE
        # -----------------------------
        if risk == "high":
            print("🛑 SANDBOX BLOCK: high risk execution denied")
            return {
                "status": "blocked",
                "reason": "high_risk"
            }

        # -----------------------------
        # DRY RUN MODE FOR MEDIUM
        # -----------------------------
        if risk == "medium":
            print("🧪 DRY RUN MODE")

            preview = action_engine.execute(brain_output)

            return {
                "status": "dry_run",
                "preview": preview
            }

        # -----------------------------
        # REAL EXECUTION
        # -----------------------------
        print("⚡ SAFE EXECUTION")

        return action_engine.execute(brain_output)