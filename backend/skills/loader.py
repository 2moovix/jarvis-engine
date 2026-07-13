import os
import importlib


def load_skills():
    skills = {}

    path = "backend/skills"

    if not os.path.exists(path):
        return {}

    for file in os.listdir(path):
        if file.endswith(".py") and file != "__init__.py":
            name = file[:-3]

            module = importlib.import_module(f"backend.skills.{name}")

            if hasattr(module, "register"):
                skills[name] = module.register()

    return skills
