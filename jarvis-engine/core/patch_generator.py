def generate_patch(task: str):
    return {
        "task": task,
        "file": "backend/auth.py",
        "action": "modify",
        "changes": [
            {
                "old": "if token == None:",
                "new": "if token is None:"
            }
        ],
        "reason": "Fix Python identity comparison",
        "risk": "low"
    }