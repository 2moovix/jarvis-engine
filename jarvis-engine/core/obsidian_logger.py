import os
from config.settings import settings


def log_patch(patch: dict):

    os.makedirs(settings.OBSIDIAN_PATH, exist_ok=True)

    filename = patch["task"].replace(" ", "_") + ".md"
    filepath = os.path.join(settings.OBSIDIAN_PATH, filename)

    content = f"""
# {patch['task']}

File: {patch['file']}
Action: {patch['action']}
Changes: {patch['changes']}
Reason: {patch['reason']}
Risk: {patch['risk']}
"""

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"🧠 Obsidian saved: {filepath}")