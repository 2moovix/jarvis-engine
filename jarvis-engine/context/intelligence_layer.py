from memory.memory_manager import MemoryManager


class IntelligenceLayer:

    def __init__(self):

        self.memory = MemoryManager()

    # -------------------------
    # MAIN ANALYSIS
    # -------------------------
    def analyze(self, user_input: str, context: dict):

        memory = self.memory.load_memory()

        patterns = self._find_patterns(user_input, memory)

        insights = self._generate_insights(patterns)

        return {
            "patterns": patterns,
            "insights": insights,
            "enhanced_context": self._enhance_context(context, insights)
        }

    # -------------------------
    def _find_patterns(self, user_input, memory):

        results = []

        for item in memory:

            data = str(item).lower()

            if user_input.lower() in data:
                results.append(item)

        return results

    # -------------------------
    def _generate_insights(self, patterns):

        if not patterns:
            return "No previous similar actions found"

        if len(patterns) > 3:
            return "Repeated issue detected (high frequency)"

        return "Similar past actions exist"

    # -------------------------
    def _enhance_context(self, context, insights):

        context["intelligence"] = {
            "insights": insights
        }

        return context