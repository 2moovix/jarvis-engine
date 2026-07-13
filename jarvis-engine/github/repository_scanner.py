import os


class RepositoryScanner:

    def __init__(self, repo_path):
        self.repo_path = repo_path

    def scan(self, repo_path=None):

        path = repo_path or self.repo_path

        results = []

        for root, dirs, files in os.walk(path):

            for file in files:

                if file.endswith(".py"):

                    results.append({
                        "file": file,
                        "path": os.path.join(root, file)
                    })

        return results