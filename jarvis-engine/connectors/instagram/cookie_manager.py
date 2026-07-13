import json
from pathlib import Path

from .config import COOKIE_FILE


class CookieManager:

    def load(self):

        if not COOKIE_FILE.exists():
            return {}

        try:
            with open(COOKIE_FILE, "r", encoding="utf-8") as f:
                content = f.read().strip()

                if not content:
                    return {}

                return json.loads(content)

        except Exception:
            return {}

    def save(self, cookies):

        with open(COOKIE_FILE, "w", encoding="utf-8") as f:
            json.dump(cookies, f, indent=4)