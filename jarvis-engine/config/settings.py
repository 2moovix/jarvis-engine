import os
from dataclasses import dataclass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@dataclass
class Settings:

    ROOT: str = ROOT

    OBSIDIAN_PATH: str = os.path.join(ROOT, "obsidian")
    MEMORY_PATH: str = os.path.join(ROOT, "memory")
    LOGS_PATH: str = os.path.join(ROOT, "logs")

    # ❌ PAS DE VOLARIO pour l’instant (important)
    GITHUB_REPO_PATH: str = ""

settings = Settings()