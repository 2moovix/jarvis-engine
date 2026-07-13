import subprocess
import datetime


class SafeExecutionController:

    def __init__(self, risk_threshold=0.7):

        self.risk_threshold = risk_threshold

    # ==========================================
    # MAIN GATE
    # ==========================================
    def validate(self, brain_output: dict):

        risk = self._compute_risk(brain_output)

        print(f"🛡️ Risk Score: {risk}")

        if risk >= self.risk_threshold:

            print("⛔ BLOCKED by Safe Mode")

            return {
                "approved": False,
                "risk": risk,
                "reason": "High risk action detected"
            }

        return {
            "approved": True,
            "risk": risk
        }

    # ==========================================
    # RISK ENGINE (SIMPLE V1)
    # ==========================================
    def _compute_risk(self, brain_output):

        score = 0.0

        action = brain_output.get("action", "")
        decision = brain_output.get("decision", "")

        # danger keywords
        dangerous_actions = [
            "delete", "remove", "overwrite", "commit", "push", "deploy"
        ]

        if action in dangerous_actions:
            score += 0.4

        if decision in ["github", "system", "patch"]:
            score += 0.3

        if brain_output.get("risk") == "high":
            score += 0.5

        return min(score, 1.0)

    # ==========================================
    # GIT BACKUP (SAFETY NET)
    # ==========================================
    def backup(self):

        try:

            timestamp = datetime.datetime.now().isoformat()

            subprocess.run(["git", "add", "."], check=True)

            subprocess.run([
                "git",
                "commit",
                "-m",
                f"[SAFE BACKUP] {timestamp}"
            ], check=True)

            print("💾 Backup created")

        except Exception as e:

            print("⚠️ Backup failed:", e)