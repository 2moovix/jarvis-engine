import os


class SmartPatchGenerator:

    def __init__(self):
        pass

    def generate(self, request: str, repo_path: str):

        request = request.lower()

        patch = {
            "task": request,
            "file": None,
            "action": "analyze",
            "changes": [],
            "reason": "",
            "risk": "low"
        }

        if "login" not in request:
            return patch

        for root, _, files in os.walk(repo_path):

            if ".git" in root or "__pycache__" in root:
                continue

            for file in files:

                if not file.endswith(".py"):
                    continue

                path = os.path.join(root, file)

                try:

                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()

                    if "token == None" in content:

                        patch["file"] = path
                        patch["action"] = "replace"

                        patch["changes"] = [
                            {
                                "old": "token == None",
                                "new": "token is None"
                            }
                        ]

                        patch["reason"] = (
                            "Use 'is None' instead of '== None' "
                            "following Python best practices."
                        )

                        return patch

                except Exception:
                    continue

        return patch