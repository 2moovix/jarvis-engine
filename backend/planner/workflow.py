from .task import Task


class Workflow:

    def __init__(self, name: str):
        self.name = name
        self.tasks = []

    def add(self, title, description, category):
        self.tasks.append(
            Task(
                title=title,
                description=description,
                category=category
            )
        )

    def build(self):
        return self.tasks