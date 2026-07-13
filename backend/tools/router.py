from backend.tools.executor import run_command, open_vscode, create_file
from backend.skills.loader import load_skills

skills = load_skills()


def tool_router(user_input: str):
    text = user_input.lower().strip()

    # ---------------- SKILLS DYNAMIQUES ----------------
    for skill_name, skill_group in skills.items():
        for key, func in skill_group.items():
            if key in text:
                return func()

    # ---------------- VS CODE ----------------
    if any(k in text for k in ["vs code", "vscode", "code editor"]):
        return open_vscode()

    # ---------------- FILE ----------------
    if "crée un fichier" in text:
        return create_file("test.txt", "Hello Jarvis")

    # ---------------- CMD ----------------
    if text.startswith("cmd "):
        return run_command(user_input[4:])

    return None
