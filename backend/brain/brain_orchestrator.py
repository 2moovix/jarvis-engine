from backend.planner.planner import Planner
from backend.router.router import Router
from backend.memory.memory_manager import MemoryManager
from backend.connectors.obsidian_connector import ObsidianConnector
from backend.connectors.github_connector import GitHubConnector


class BrainOrchestrator:

    def __init__(self):

        self.planner = Planner()
        self.router = Router()
        self.memory = MemoryManager()
        self.obsidian = ObsidianConnector()

        # ⚠️ À TERME -> mettre en .env
        self.github = GitHubConnector(
            token="TON_TOKEN_ICI",
            repo="2moovix/Volario"
        )

    # ----------------------------
    # INTENT CLASSIFICATION
    # ----------------------------
    def classify_intent(self, user_input: str):

        text = user_input.lower()

        if any(k in text for k in [
            "github", "repo", "commit", "push", "code", "bug",
            "refactor", "volario", "backend", "frontend"
        ]):
            return "project"

        if any(k in text for k in [
            "business", "growth", "marketing", "seo", "argent"
        ]):
            return "business"

        return "conversation"

    # ----------------------------
    # OBSIDIAN CONTEXT
    # ----------------------------
    def get_obsidian_context(self):

        try:
            notes = self.obsidian.read_vault()

            if not notes:
                return ""

            context = "\n[OBSIDIAN CONTEXT]\n"

            for note in notes[:8]:
                content = note.get("content", "")
                context += f"\n- {note.get('file')}:\n{content[:300]}\n"

            return context

        except Exception:
            return ""

    # ----------------------------
    # GITHUB CONTEXT (NEW)
    # ----------------------------
    def get_github_context(self):

        try:
            data = self.github.analyze_repo()

            if not isinstance(data, dict):
                return ""

            analysis = data.get("analysis", [])

            context = "\n[GITHUB CONTEXT]\n"

            for file in analysis[:8]:
                context += f"\n- {file['file']} ({file['lines']} lines)\n"

            return context

        except Exception:
            return ""

    # ----------------------------
    # PROACTIVE THINKING
    # ----------------------------
    def proactive_thinking(self, user_input: str):

        text = user_input.lower()
        suggestions = []

        if "volario" in text:
            suggestions.append("Analyser GitHub + Obsidian ensemble ?")

        if "bug" in text:
            suggestions.append("Scan automatique du repo pour bugs ?")

        if "améliore" in text:
            suggestions.append("Générer roadmap + patchs GitHub ?")

        return suggestions

    # ----------------------------
    # CONTEXT ENGINE (CORE BRAIN)
    # ----------------------------
    def build_context(self, user_input: str):

        events = self.memory.get_recent_events(5)
        volario_state = self.memory.get_fact("volario") or "idle"

        github_context = self.get_github_context()
        obsidian_context = self.get_obsidian_context()

        return f"""
[SYSTEM CONTEXT]

Project: Volario
State: {volario_state}

Recent events:
{events}

{github_context}

{obsidian_context}

INSTRUCTION:
You are a CTO AI agent. Think like a senior software architect.
Focus: architecture, scalability, debugging, product strategy.
"""

    # ----------------------------
    # TASK EXECUTION CORE
    # ----------------------------
    def execute_task(self, task):

        connector = self.router.get_connector(task)

        task.description = self.build_context(task.title) + "\n\n" + task.description

        return connector.execute(task)

    # ----------------------------
    # CONVERSATION MODE
    # ----------------------------
    def handle_conversation(self, user_input: str):

        self.memory.add_event(user_input, "user_input")

        task = type("Task", (), {
            "title": user_input,
            "description": user_input,
            "category": "conversation"
        })()

        result = self.execute_task(task)

        return {
            "type": "conversation",
            "result": result,
            "suggestions": self.proactive_thinking(user_input)
        }

    # ----------------------------
    # PROJECT MODE (CTO ACTIVE)
    # ----------------------------
    def handle_project(self, user_input: str):

        self.memory.set_fact("volario", "active_cto_mode")

        plan = self.planner.plan(user_input)

        results = []

        subtasks = getattr(plan, "subtasks", None)

        if not subtasks:
            subtasks = [type("Task", (), {
                "title": user_input,
                "description": user_input,
                "category": "project"
            })()]

        for task in subtasks:

            result = self.execute_task(task)

            self.memory.add_event(task.title, "cto_task")

            results.append({
                "task": task.title,
                "result": result
            })

        return {
            "type": "cto_active",
            "project": "Volario",
            "input": user_input,
            "tasks": results,
            "next_actions": [
                "Connect GitHub deeper (diff + commits analysis)",
                "Generate patch files automatically",
                "Build full roadmap from code + notes"
            ]
        }

    # ----------------------------
    # BUSINESS MODE
    # ----------------------------
    def handle_business(self, user_input: str):

        plan = self.planner.plan(user_input)

        results = []

        subtasks = getattr(plan, "subtasks", [])

        for task in subtasks:

            result = self.execute_task(task)

            self.memory.add_event(task.title, "business_task")

            results.append({
                "task": task.title,
                "result": result
            })

        return {
            "type": "business_cto",
            "input": user_input,
            "results": results,
            "growth_actions": [
                "Analyse marché Volario",
                "Optimisation monétisation",
                "Amélioration rétention utilisateur"
            ]
        }

    # ----------------------------
    # ENTRY POINT
    # ----------------------------
    def process(self, user_input: str):

        mode = self.classify_intent(user_input)

        print(f"[BRAIN v6.5] mode = {mode}")

        if mode == "conversation":
            return self.handle_conversation(user_input)

        if mode == "project":
            return self.handle_project(user_input)

        if mode == "business":
            return self.handle_business(user_input)

        return self.handle_conversation(user_input)