from .task import Task


class Planner:

    def plan(self, objective: str):

        objective = objective.lower()

        root = Task(
            title=objective,
            description=objective,
            category="objective"
        )

        if "volario" in objective:

            root.add_subtask(Task(
                "Architecture",
                "Analyser l'architecture du projet",
                "architecture"
            ))

            root.add_subtask(Task(
                "Backend",
                "Analyser le backend",
                "backend"
            ))

            root.add_subtask(Task(
                "Frontend",
                "Analyser le frontend",
                "frontend"
            ))

            root.add_subtask(Task(
                "Business",
                "Analyser les opportunités business",
                "business"
            ))

            root.add_subtask(Task(
                "Roadmap",
                "Préparer une roadmap",
                "roadmap"
            ))

        return root