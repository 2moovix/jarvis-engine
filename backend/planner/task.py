from dataclasses import dataclass, field
from typing import List


@dataclass
class Task:
    title: str
    description: str
    category: str = "general"
    priority: int = 1
    subtasks: List["Task"] = field(default_factory=list)

    def add_subtask(self, task: "Task"):
        self.subtasks.append(task)

    def __str__(self):
        return f"[{self.category}] {self.title}"