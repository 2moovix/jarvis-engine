import traceback


class SafeExecutionControllerV2:

    def __init__(self):

        self.risk_keywords = [
            "delete", "remove", "rm -rf",
            "shutdown", "format", "drop",
            "os.system", "subprocess",
            "kill", "overwrite"
        ]

    def validate(self, action_packet: dict):

        try:

            action = str(action_packet.get("action", "")).lower()
            request = str(action_packet.get("request", "")).lower()

            text = action + " " + request

            risk_score = self._calculate_risk(text)

            if risk_score > 0.8:
                return {
                    "approved": False,
                    "risk": risk_score,
                    "reason": "high_risk"
                }

            if self._contains_forbidden(text):
                return {
                    "approved": False,
                    "risk": 1.0,
                    "reason": "forbidden_pattern"
                }

            return {
                "approved": True,
                "risk": risk_score
            }

        except Exception as e:

            return {
                "approved": False,
                "risk": 1.0,
                "error": str(e),
                "trace": traceback.format_exc()
            }

    def _calculate_risk(self, text: str):

        score = 0.1
        text = text.lower()

        if "github" in text:
            score += 0.1

        if "execute" in text:
            score += 0.2

        if "system" in text:
            score += 0.2

        if "patch" in text:
            score += 0.2

        for k in self.risk_keywords:
            if k in text:
                score += 0.5

        return min(score, 1.0)

    def _contains_forbidden(self, text: str):

        text = text.lower()

        return any(k in text for k in self.risk_keywords)

    def validate_patch(self, patch: dict):

        forbidden = ["rm", "delete", "format", "os.system", "subprocess"]

        text = str(patch).lower()

        return not any(f in text for f in forbidden)