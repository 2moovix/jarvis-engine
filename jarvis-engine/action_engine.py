from core.obsidian_logger import log_patch
from github_reader.repo_reader import get_repo_context
from patch_engine.smart_patch_generator import SmartPatchGenerator
from patch_engine.patch_applier import PatchApplier


class ActionEngine:

    def __init__(self):
        self.generator = SmartPatchGenerator()
        self.applier = PatchApplier()

    # =========================================================
    # MAIN EXECUTION ENTRY
    # =========================================================
    def execute(self, brain_output: dict):

        decision = brain_output.get("decision")
        request = brain_output.get("request")
        risk = brain_output.get("risk", {"level": "low"})

        print(f"\n⚙️ EXECUTION MODE: {decision}")
        print(f"⚠️ RISK LEVEL: {risk.get('level')}")

        # -----------------------------
        # BLOCK HIGH RISK
        # -----------------------------
        if risk.get("level") == "high":
            print("🛑 BLOCKED: Human approval required")
            return {
                "status": "blocked",
                "reason": "high_risk_detected"
            }

        # -----------------------------
        # WARN MEDIUM RISK
        # -----------------------------
        if risk.get("level") == "medium":
            print("⚠️ WARNING: Medium risk execution")

        # -----------------------------
        # ROUTING
        # -----------------------------
        if decision == "patch" or decision == "patch_with_warning":
            return self._handle_patch(request)

        if decision == "review_required":
            return {
                "status": "waiting_review",
                "message": "Manual approval needed"
            }

        if decision == "conversation":
            return self._handle_conversation(request)

        return {
            "status": "unknown_action"
        }

    # =========================================================
    # PATCH PIPELINE
    # =========================================================
    def _handle_patch(self, request):

        print("\n🧠 Generating patch...")

        repo_path = get_repo_context()

        patch = self.generator.generate(
            request,
            repo_path
        )

        print("\n📦 PATCH GENERATED:")
        print(patch)

        # -----------------------------
        # APPLY PATCH SAFELY
        # -----------------------------
        print("\n⚡ Applying patch...")

        result = self.applier.apply(patch)

        # -----------------------------
        # OBSIDIAN LOG
        # -----------------------------
        log_patch(patch)

        print("\n🧠 Patch execution complete")

        return {
            "status": "executed",
            "patch": patch,
            "applied": result
        }

    # =========================================================
    # CONVERSATION MODE
    # =========================================================
    def _handle_conversation(self, request):

        return {
            "status": "conversation",
            "response": f"Je comprends : {request}"
        }