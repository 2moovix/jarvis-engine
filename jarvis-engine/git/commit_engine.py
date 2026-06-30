import subprocess
from datetime import datetime


class CommitEngine:

    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    # -----------------------------
    # SAFE STAGE (IMPORTANT UPGRADE)
    # -----------------------------
    def stage_files(self, files: list):

        try:
            for file in files:

                subprocess.run(
                    ["git", "add", file],
                    cwd=self.repo_path,
                    check=True
                )

            return True

        except Exception as e:
            print("Stage error:", e)
            return False

    # -----------------------------
    # COMMIT ONLY STAGED FILES
    # -----------------------------
    def commit(self, message: str):

        try:

            full_message = f"[JARVIS V2] {message} - {datetime.now().isoformat()}"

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
    # MAIN EXECUTION (SAFE FLOW)
    # -----------------------------
    def execute(self, patch: dict):

        task = patch.get("task", "update-code")

        file = patch.get("file")

        print("\n🧠 JARVIS V2 GIT ENGINE")
        print("Task:", task)
        print("Target file:", file)

        # 🔥 IMPORTANT SAFETY CHECK
        if not file:
            print("❌ No file specified → abort")
            return {"status": "failed", "reason": "no file"}

        confirm = input("\n⚠️ Apply this change? (y/n): ")

        if confirm.lower() != "y":
            print("❌ Cancelled by user")
            return {"status": "cancelled"}

        print("\n📦 Staging only affected file...")

        self.stage_files([file])

        print("📦 Committing...")

        success = self.commit(task)

        print("🧾 Logging to Obsidian...")

        try:
            from core.obsidian_logger import log_patch
            log_patch(patch)
        except:
            pass

        return {
            "status": "success" if success else "failed",
            "file": file
        }