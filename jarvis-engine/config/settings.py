import os
from dataclasses import dataclass, field

# =====================================================
# ROOT
# =====================================================

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# =====================================================
# SETTINGS
# =====================================================

@dataclass
class Settings:

    # -------------------------------------------------
    # PATHS
    # -------------------------------------------------

    ROOT: str = ROOT

    DATA_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "data"))

    MEMORY_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "memory"))

    LOGS_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "logs"))

    OBSIDIAN_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "obsidian"))

    CACHE_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "cache"))

    EXPORT_PATH: str = field(default_factory=lambda: os.path.join(ROOT, "exports"))

    # -------------------------------------------------
    # GITHUB
    # -------------------------------------------------

    GITHUB_REPO_PATH: str = ""

    # -------------------------------------------------
    # INSTAGRAM
    # -------------------------------------------------

    INSTAGRAM_COLLECTION: str = "Claude Code"

    INSTAGRAM_SYNC_INTERVAL: int = 30

    INSTAGRAM_MAX_REELS: int = 25

    INSTAGRAM_ONLY_NEW: bool = True

    # -------------------------------------------------
    # CLAUDE
    # -------------------------------------------------

    CLAUDE_ENABLED: bool = True

    CLAUDE_MODEL: str = "claude"

    # -------------------------------------------------
    # MEMORY GRAPH
    # -------------------------------------------------

    MEMORY_GRAPH_AUTOSAVE: bool = True

    MEMORY_GRAPH_FILE: str = field(
        default_factory=lambda: os.path.join(ROOT, "memory", "graph.json")
    )

    # -------------------------------------------------
    # AUTONOMOUS LOOP
    # -------------------------------------------------

    LOOP_INTERVAL: int = 30

    SAFE_MODE: bool = True

    MAX_ITERATIONS: int = 0

    # -------------------------------------------------
    # DEBUG
    # -------------------------------------------------

    DEBUG: bool = True

    VERBOSE: bool = True


settings = Settings()

# =====================================================
# CREATE DIRECTORIES
# =====================================================

for path in [
    settings.DATA_PATH,
    settings.MEMORY_PATH,
    settings.LOGS_PATH,
    settings.OBSIDIAN_PATH,
    settings.CACHE_PATH,
    settings.EXPORT_PATH,
]:
    os.makedirs(path, exist_ok=True)