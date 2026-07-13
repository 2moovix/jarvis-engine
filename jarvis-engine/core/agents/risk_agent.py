class RiskAgent:

    def act(self, input_data):

        text = str(input_data).lower()

        if "delete" in text:
            return {"plan": "block", "confidence": 0.95}

        return {"plan": "safe_execute", "confidence": 0.8}