import json
import os
import requests
import re

from connectors.base.base_connector import BaseConnector


class InstagramConnectorV3(BaseConnector):

    def __init__(self):

        super().__init__("instagram")

        # HTTP session (browser simulation)
        self.session = requests.Session()

        self.cookies = {}
        self.connected = False

    # =====================================================
    # BASE METHODS
    # =====================================================

    def analyze(self, data=None):

        return {
            "status": "ok",
            "type": "instagram_analysis",
            "data": data
        }

    def disconnect(self):

        print("📴 Instagram disconnected")

        self.connected = False

        return True

    def search(self, query: str):

        print(f"🔎 Instagram search: {query}")

        return []

    # =====================================================
    # SESSION LOADER
    # =====================================================

    def load_session(self):

        path = "config/instagram_session.json"

        if not os.path.exists(path):
            print("❌ Missing session file")
            return False

        with open(path, "r") as f:
            self.cookies = json.load(f)

        for k, v in self.cookies.items():
            self.session.cookies.set(k, v)

        print("🔐 Session loaded")

        return True

    # =====================================================
    # CONNECTION
    # =====================================================

    def connect(self):

        print("📱 Connecting Instagram V3.4...")

        if self.load_session():
            self.connected = True
            print("✅ Connected via session cookies")
        else:
            self.connected = False
            print("❌ Connection failed")

        return self.connected

    # =====================================================
    # HTTP CORE
    # =====================================================

    def _get(self, url):

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "*/*"
        }

        try:
            r = self.session.get(url, headers=headers)
            return r.text
        except Exception as e:
            print("❌ HTTP error:", e)
            return ""

    def _get_json(self, url):

        headers = {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json",
            "X-IG-App-ID": "936619743392459"
        }

        try:
            r = self.session.get(url, headers=headers)
            return r.json()
        except Exception as e:
            print("❌ JSON error:", e)
            return {}

    # =====================================================
    # GRAPH PROFILE FETCH (REAL ENTRY)
    # =====================================================

    def get_profile_json(self, username: str):

        print(f"📡 Fetching profile JSON: {username}")

        url = f"https://i.instagram.com/api/v1/users/web_profile_info/?username={username}"

        return self._get_json(url)

    # =====================================================
    # PROFILE PAGE FETCH
    # =====================================================

    def get_profile_page(self):

        print("📡 Fetching Instagram page...")

        url = "https://www.instagram.com/"

        return self._get(url)

    # =====================================================
    # REELS EXTRACTION (SAFE FALLBACK)
    # =====================================================

    def extract_reels_from_html(self, html: str):

        pattern = r"https://www\.instagram\.com/reel/[A-Za-z0-9_-]+"

        matches = re.findall(pattern, html)

        reels = list(set(matches))

        return [
            {
                "type": "reel",
                "url": r
            }
            for r in reels
        ]

    # =====================================================
    # SAVED REELS (PIPELINE READY)
    # =====================================================

    def get_saved_reels(self):

        print("🎬 Getting saved reels V3.4...")

        html = self.get_profile_page()

        reels = self.extract_reels_from_html(html)

        return {
            "source": "v3.4_fallback",
            "reels": reels
        }

    # =====================================================
    # SAVED POSTS
    # =====================================================

    def get_saved_posts(self):

        print("📚 Getting saved posts...")

        return {
            "source": "v3.4_fallback",
            "posts": []
        }

    # =====================================================
    # COLLECTIONS
    # =====================================================

    def get_collections(self):

        print("📂 Getting collections...")

        return {
            "source": "v3.4_fallback",
            "collections": []
        }

    # =====================================================
    # PIPELINE ENTRY (IMPORTANT FOR V4)
    # =====================================================

    def sync(self):

        if not self.connected:
            self.connect()

        return {
            "posts": self.get_saved_posts(),
            "reels": self.get_saved_reels(),
            "collections": self.get_collections()
        }

    # =====================================================
    # MEMORY READY OUTPUT
    # =====================================================

    def to_events(self, data):

        events = []

        for p in data.get("posts", {}).get("posts", []):
            events.append({
                "type": "instagram_post",
                "content": p
            })

        for r in data.get("reels", {}).get("reels", []):
            events.append({
                "type": "instagram_reel",
                "content": r
            })

        return events

    # =====================================================
    # STATUS
    # =====================================================

    def status(self):

        return {
            "name": self.name,
            "connected": self.connected,
            "session_loaded": bool(self.cookies),
            "version": "V3.4"
        }