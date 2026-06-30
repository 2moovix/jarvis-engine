import os


class RepositoryScanner:

    def __init__(self, repo_path):

        self.repo_path = repo_path

    def scan(self):

        data = {
            "python_files": [],
            "folders": [],
            "file_count": 0
        }

        if not os.path.exists(self.repo_path):
            return data

        for root, dirs, files in os.walk(self.repo_path):

            # Ignore les dossiers inutiles
            dirs[:] = [
                d for d in dirs
                if d not in [
                    "__pycache__",
                    ".git",
                    ".venv",
                    "venv",
                    ".idea",
                    ".vscode"
                ]
            ]

            for directory in dirs:

                folder = os.path.relpath(
                    os.path.join(root, directory),
                    self.repo_path
                )

                data["folders"].append(folder)

            for file in files:

                if file.endswith(".py"):

                    path = os.path.relpath(
                        os.path.join(root, file),
                        self.repo_path
                    )

                    data["python_files"].append(path)

        data["file_count"] = len(data["python_files"])

        return data