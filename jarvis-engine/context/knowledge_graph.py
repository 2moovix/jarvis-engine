import os
import ast


class KnowledgeGraph:

    def __init__(self, repo_path):

        self.repo_path = repo_path

    def build(self):

        graph = []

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

                    imports = []

                    for node in ast.walk(tree):

                        if isinstance(node, ast.Import):

                            for alias in node.names:
                                imports.append(alias.name)

                        elif isinstance(node, ast.ImportFrom):

                            if node.module:
                                imports.append(node.module)

                    graph.append({

                        "file": os.path.relpath(
                            path,
                            self.repo_path
                        ),

                        "imports": sorted(list(set(imports)))

                    })

                except Exception:

                    pass

        return graph