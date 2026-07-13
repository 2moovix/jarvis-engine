import requests

from connectors.instagram.config import (
    INSTAGRAM_BASE_URL,
    USER_AGENT
)

from connectors.instagram.cookie_manager import CookieManager


class InstagramClient:

    def __init__(self):

        self.session = requests.Session()

        self.cookies = CookieManager().load()

        self.session.headers.update({
            "User-Agent": USER_AGENT,
            "Accept": "*/*",
            "Connection": "keep-alive"
        })

        self.session.cookies.update(self.cookies)

        self.connected = False

    # =====================================================
    # CONNECT (SIMULATED AUTH LAYER)
    # =====================================================
    def connect(self):

        print("🔐 Connecting to Instagram session...")

        if self.cookies:
            self.connected = True
            print("✅ Instagram session loaded from cookies")
        else:
            print("⚠️ No cookies found (read-only mode)")

        return self.connected

    # =====================================================
    # GENERIC GET
    # =====================================================
    def get(self, path: str):

        url = f"{INSTAGRAM_BASE_URL}/{path}"

        response = self.session.get(url)

        try:
            return response.json()
        except:
            return {"raw": response.text}

    # =====================================================
    # SIMULATED SAVED MEDIA FETCH
    # (on branchera l'API réelle après)
    # =====================================================
    def get_saved_media(self):

        print("📥 Fetching saved media...")

        # Placeholder structure (on remplacera avec vraie API / scraping)
        return [
            {
                "id": "demo_1",
                "caption": "Example reel",
                "user": "demo_user",
                "code": "https://instagram.com/reel/demo1"
            }
        ]