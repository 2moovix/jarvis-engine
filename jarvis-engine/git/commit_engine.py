import subprocess
from datetime import datetime


class CommitEngine:

    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    # -----------------------------
    # CREATE BRANCH
    # -----------------------------
    def create_branch(self, branch_name: str):

        try:
            subprocess.run(
                ["git", "checkout", "-b", branch_name],
                cwd=self.repo_path,
                check=True
            )
            return True

        except Exception as e:
            print("Branch error:", e)
            return False

    # -----------------------------
    # COMMIT CHANGES
    # -----------------------------
    def commit(self, message: str):

        try:
            subprocess.run(
                ["git", "add", "."],
                cwd=self.repo_path,
                check=True
            )

            full_message = f"[JARVIS] {message} - {datetime.now().isoformat()}"

            subprocess.run(
                ["git", "commit", "-m", full_message],
                cwd=self.repo_path,
                check=True
            )

            return True

        except Exception as e:
            print("Commit error:", e)
            return False

    # -----------------------------
    # AUTO FLOW (BRANCH + COMMIT)
    # -----------------------------
    def execute(self, patch: dict):

        task = patch.get("task", "update-code")

        branch_name = "jarvis/" + task.replace(" ", "-")[:40]

        print(f"🌿 Creating branch: {branch_name}")

        self.create_branch(branch_name)

        print("📦 Committing changes...")

        success = self.commit(task)

        return {
            "branch": branch_name,
            "commit_success": success
        }