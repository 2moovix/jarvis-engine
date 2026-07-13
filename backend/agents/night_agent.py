import os
from backend.memory.memory import get_all_memory, get_recent


class NightAgent:

    def __init__(self):
        self.root = "C:/Users/thoma/JarvisOS"

    def scan_project(self):
        files = []
        for root, _, f_list in os.walk(self.root):
            for f in f_list:
                if f.endswith(".py"):
                    files.append(os.path.join(root, f))
        return files

    def classify_file(self, path):
        path = path.lower()

        if "voice" in path:
            return "voice_system"
        if "brain" in path:
            return "core_brain"
        if "memory" in path:
            return "memory_system"
        if "api" in path:
            return "backend_api"
        if "skills" in path:
            return "skills_system"

        return "other"

    def analyze_context(self):
        return {
            "memory": get_all_memory(),
            "events": get_recent(10)
        }

    def generate_report(self):

        files = self.scan_project()
        context = self.analyze_context()

        structure = {}

        for f in files:
            category = self.classify_file(f)

            if category not in structure:
                structure[category] = []

            structure[category].append(f)

        report = "\n🌙 NIGHT AGENT V3\n"

        report += "\n🧠 MEMORY:\n"
        for k, v in context["memory"].items():
            report += f"- {k}: {v}\n"

        report += "\n🏗️ STRUCTURE:\n"
        for k, v in structure.items():
            report += f"- {k}: {len(v)} files\n"

        return report


if __name__ == "__main__":
    agent = NightAgent()
    print(agent.generate_report())