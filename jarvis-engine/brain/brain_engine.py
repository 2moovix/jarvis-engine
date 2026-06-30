from context.context_builder import ContextBuilder
from context.intelligence_layer import IntelligenceLayer


class BrainEngine:

    def __init__(self):
        self.context_builder = ContextBuilder()
        self.intelligence = IntelligenceLayer()

    def think(self, user_input: str):

        print("\n🧠 Building context...")

        # Construction du contexte
        context = self.context_builder.build(user_input)

        # Enrichissement grâce à la mémoire
        intelligence = self.intelligence.analyze(user_input, context)
        context = intelligence["enhanced_context"]

        print("📦 Context built")

        # Décision
        decision = self._decide(user_input)

        return {
            "request": user_input,
            "context": context,
            "decision": decision
        }

    def _decide(self, user_input: str):

        text = user_input.lower()

        if any(word in text for word in [
            "fix", "bug", "error", "issue", "login"
        ]):
            return "patch"

        if any(word in text for word in [
            "repo", "github", "code", "project"
        ]):
            return "github"

        if any(word in text for word in [
            "obsidian", "note", "memory"
        ]):
            return "obsidian"

        return "chat"