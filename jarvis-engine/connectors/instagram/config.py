from pathlib import Path

# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).parent

COOKIE_FILE = BASE_DIR / "cookies.json"

# Le chemin vers ton Vault Obsidian.
# Tu pourras le modifier plus tard.
OBSIDIAN_VAULT = Path.home() / "Documents" / "ObsidianVault"

# =====================================================
# INSTAGRAM
# =====================================================

INSTAGRAM_BASE_URL = "https://www.instagram.com"

USER_AGENT = (
    "Mozilla/5.0 "
    "(Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 "
    "(KHTML, like Gecko) "
    "Chrome/137.0 Safari/537.36"
)