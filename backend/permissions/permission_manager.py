class PermissionManager:

    def __init__(self):
        self.rules = {
            "ollama": True,
            "claude": True,
            "github": False,
            "filesystem_write": False,
            "filesystem_read": True,
            "execute_code": False
        }

    def is_allowed(self, action: str) -> bool:
        return self.rules.get(action, False)

    def require_approval(self, action: str) -> bool:
        return not self.is_allowed(action)