from core.obsidian_logger import log_patch
from github_reader.repo_reader import get_repo_context
from memory.memory_manager import MemoryManager


class ActionEngine:

    def __init__(self):
        self.memory = MemoryManager()

    # -------------------------------------------------
    # MAIN EXECUTION
    # -------------------------------------------------
    def execute(self, brain_output: dict):

        decision = brain_output.get("decision")
        request = brain_output.get("request")

        if decision == "patch":
            return self._handle_patch(request)

        if decision == "github":
            return self._handle_github()

        if decision == "obsidian":
            return self._handle_obsidian()

        return self._handle_conversation(request)

    # -------------------------------------------------
    # PATCH
    # -------------------------------------------------
    def _handle_patch(self, request):

        patch = {
            "task": request,
            "file": "unknown.py",
            "action": "modify",
            "changes": [],
            "reason": "auto-generated",
            "risk": "medium"
        }

        log_patch(patch)

        self.memory.save_event({
            "type": "patch",
            "task": request
        })

        return patch

    # -------------------------------------------------
    # GITHUB
    # -------------------------------------------------
    def _handle_github(self):

        repo = get_repo_context()

        return {
            "type": "github",
            "repo": repo
        }

    # -------------------------------------------------
    # OBSIDIAN
    # -------------------------------------------------
    def _handle_obsidian(self):

        return {
            "type": "obsidian",
            "status": "connected"
        }

    # -------------------------------------------------
    # CHAT
    # -------------------------------------------------
    def _handle_conversation(self, request):

        return {
            "type": "conversation",
            "response": f"Je comprends : {request}"
        }