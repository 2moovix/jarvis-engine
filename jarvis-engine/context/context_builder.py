from config.settings import settings


class ContextBuilder:

    def build(self, user_input: str):

        return {
            "user_request": user_input,
            "github_context": self._github(),
            "obsidian_context": settings.OBSIDIAN_PATH,
            "memory_context": "not implemented",
            "project_context": "Jarvis V1 stable"
        }

    def _github(self):
        if not settings.GITHUB_REPO_PATH:
            return "No repo configured"
        return "Repo feature disabled for now"