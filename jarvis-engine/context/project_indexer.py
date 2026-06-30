import os
import ast


class ProjectIndexer:

    def __init__(self, repo_path):

        self.repo_path = repo_path

    def build_index(self):

        project = []

        for root, _, files in os.walk(self.repo_path):

            if ".git" in root or "__pycache__" in root:
                continue

            for file in files:

                if not file.endswith(".py"):
                    continue

                path = os.path.join(root, file)

                try:

                    with open(path, "r", encoding="utf-8") as f:
                        source = f.read()

                    tree = ast.parse(source)

                    classes = []
                    functions = []

                    for node in ast.walk(tree):

                        if isinstance(node, ast.ClassDef):
                            classes.append(node.name)

                        elif isinstance(node, ast.FunctionDef):
                            functions.append(node.name)

                    project.append({
                        "file": os.path.relpath(path, self.repo_path),
                        "classes": classes,
                        "functions": functions
                    })

                except Exception:
                    continue

        return project
        