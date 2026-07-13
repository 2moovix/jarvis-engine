from connectors.instagram.api.instagram_client import InstagramClient
from connectors.instagram.parser.reel_parser import ReelParser
from connectors.instagram.export.obsidian_exporter import ObsidianExporter


class SyncService:

    def __init__(self, vault_path):

        self.client = InstagramClient()
        self.parser = ReelParser()
        self.exporter = ObsidianExporter(vault_path)

    # =====================================================
    # MAIN PIPELINE
    # =====================================================
    def sync_saved_reels(self):

        print("\n📥 SYNC START → Instagram Saved Reels")

        # 1. CONNECT
        self.client.connect()

        # 2. FETCH RAW DATA
        raw_reels = self.client.get_saved_media()

        print(f"📦 Raw items fetched: {len(raw_reels)}")

        results = []

        # 3. PROCESS EACH ITEM
        for raw in raw_reels:

            # PARSE → STRUCTURE
            reel = self.parser.parse(raw)

            print(f"🎬 Parsed reel: {reel.id}")

            # EXPORT → OBSIDIAN
            file_path = self.exporter.export({
                "id": reel.id,
                "caption": reel.caption,
                "author": reel.author,
                "url": reel.url
            })

            results.append({
                "reel": reel,
                "file": str(file_path)
            })

        print("\n✅ SYNC COMPLETE")

        return results