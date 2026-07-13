import copy
import traceback


class ExecutionSandboxV2Hardened:

    def __init__(self):

        # =====================================================
        # GLOBAL POLICIES
        # =====================================================
        self.blocked_keywords = [
            "rm -rf",
            "delete all",
            "format",
            "wipe",
            "drop database"
        ]

        self.high_risk_actions = [
            "delete",
            "overwrite",
            "commit force",
            "push force"
        ]

    # =====================================================
    # MAIN ENTRY
    # =====================================================
    def validate(self, context: dict):

        plan = context.get("plan", [])
        request = context.get("request", "")

        risk_score = self._risk_analysis(plan, request)

        if risk_score > 0.8:
            return {
                "approved": False,
                "risk": risk_score,
                "reason": "CRITICAL_RISK_DETECTED"
            }

        return {
            "approved": True,
            "risk": risk_score
        }

    # =====================================================
    # RISK ANALYSIS ENGINE (V2 HARDENED)
    # =====================================================
    def _risk_analysis(self, plan, request):

        risk = 0.0

        text = str(plan + [request]).lower()

        # -------------------------------------------------
        # 1. BLOCKED KEYWORDS (HARD STOP)
        # -------------------------------------------------
        for word in self.blocked_keywords:
            if word in text:
                return 1.0  # instant kill switch

        # -------------------------------------------------
        # 2. HIGH RISK ACTIONS
        # -------------------------------------------------
        for action in self.high_risk_actions:
            if action in text:
                risk += 0.4

        # -------------------------------------------------
        # 3. COMPLEXITY FACTOR
        # -------------------------------------------------
        if len(plan) > 10:
            risk += 0.2

        # -------------------------------------------------
        # 4. AUTONOMY FACTOR (loop risk)
        # -------------------------------------------------
        if "loop" in text or "autonomous" in text:
            risk += 0.2

        # -------------------------------------------------
        # clamp
        # -------------------------------------------------
        return min(risk, 1.0)

    # =====================================================
    # SIMULATION ENGINE (DRY RUN)
    # =====================================================
    def simulate(self, plan, context):

        simulated = copy.deepcopy(plan)

        modifications = []

        for i, step in enumerate(simulated):

            step_str = str(step).lower()

            if "delete" in step_str:
                simulated[i] = "SAFE_" + step
                modifications.append(step)

        return {
            "original": plan,
            "simulated": simulated,
            "modified": len(modifications) > 0,
            "modifications": modifications
        }

    # =====================================================
    # POST EXECUTION CHECK
    # =====================================================
    def postcheck(self, results):

        failed = [r for r in results if r.get("status") == "failed"]

        return {
            "issue": len(failed) > 0,
            "failed_steps": failed,
            "health": "ok" if len(failed) == 0 else "unstable"
        }

    # =====================================================
    # EMERGENCY STOP
    # =====================================================
    def emergency_stop(self, reason):

        return {
            "status": "EMERGENCY_STOP",
            "reason": reason
        }