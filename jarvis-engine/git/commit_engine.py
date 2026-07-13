import subprocess
from datetime import datetime
from git.diff_engine import DiffEngine


class CommitEngine:

    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        self.diff_engine = DiffEngine()

    # -----------------------------
    # BRANCH SAFE
    # -----------------------------
    def ensure_branch(self, branch_name: str):

        result = subprocess.run(
            ["git", "branch", "--list", branch_name],
            cwd=self.repo_path,
            capture_output=True,
            text=True
        )

        if branch_name in result.stdout:
            print(f"🌿 Switching to existing branch: {branch_name}")
            subprocess.run(["git", "checkout", branch_name], cwd=self.repo_path, check=True)
        else:
            print(f"🌿 Creating branch: {branch_name}")
            subprocess.run(["git", "checkout", "-b", branch_name], cwd=self.repo_path, check=True)

    # -----------------------------
    # SMART STAGING
    # -----------------------------
    def stage_file(self, file: str):
        subprocess.run(["git", "add", file], cwd=self.repo_path, check=True)

    # -----------------------------
    # AI COMMIT MESSAGE
    # -----------------------------
    def generate_commit_message(self, patch: dict):

        task = patch.get("task", "update code")
        file = patch.get("file", "")

        return f"{task} in {file}"

    # -----------------------------
    # DIFF PREVIEW (CRITICAL)
    # -----------------------------
    def preview_diff(self, patch: dict):

        old = patch.get("old_code", "")
        new = patch.get("new_code", "")

        if not old or not new:
            print("⚠️ No diff data available")
            return

        diff = self.diff_engine.generate(old, new)

        print("\n🧠 DIFF PREVIEW:")
        print(diff)

    # -----------------------------
    # COMMIT
    # -----------------------------
    def commit(self, message: str):

        full_message = f"[JARVIS V3] {message} - {datetime.now().isoformat()}"

        subprocess.run(
            ["git", "commit", "-m", full_message],
            cwd=self.repo_path,
            check=True
        )

    # -----------------------------
    # OBSIDIAN DOC
    # -----------------------------
    def log_to_obsidian(self, patch: dict):

        try:
            from core.obsidian_logger import log_patch
            log_patch(patch)
        except:
            pass

    # -----------------------------
    # MAIN PIPELINE (FINAL V3)
    # -----------------------------
    def execute(self, patch: dict):

        task = patch.get("task")
        file = patch.get("file")

        branch = f"jarvis/{task.replace(' ', '-')}"

        print("\n🚀 JARVIS GIT ENGINE V3 (FINAL)")
        print("Task:", task)
        print("File:", file)

        if not file:
            return {"status": "failed", "reason": "no file"}

        # 🌿 branch management
        self.ensure_branch(branch)

        # 👀 DIFF PREVIEW (IMPORTANT STEP)
        self.preview_diff(patch)

        # ⚠️ APPROVAL GATE
        confirm = input("\n⚠️ Approve this change? (y/n): ")

        if confirm.lower() != "y":
            print("❌ Cancelled by user")
            return {"status": "cancelled"}

        # 📦 staging
        self.stage_file(file)

        # 🧠 AI commit message
        message = self.generate_commit_message(patch)

        print("\n📦 Committing...")
        self.commit(message)

        # 🧾 obsidian log
        self.log_to_obsidian(patch)

        return {
            "status": "success",
            "branch": branch,
            "file": file
        }