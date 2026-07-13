from connectors.instagram.services.sync_service import SyncService


class InstagramConnector:

    def __init__(self):

        self.name = "instagram"
        self.connected = False

        # Vault Obsidian (tu peux changer plus tard)
        self.sync_service = SyncService(
            vault_path="C:/Users/thoma/ObsidianVault"
        )

    # =====================================================
    # CONNECTOR LIFECYCLE
    # =====================================================
    def connect(self):

        print("🔌 Instagram Connector connecting...")

        self.connected = True

        print("✅ Instagram Connector ready")

        return self.connected

    # =====================================================
    # MAIN ACTIONS
    # =====================================================
    def sync(self):

        """
        Main entry point used by Orchestrator / Pipeline
        """

        return self.sync_service.sync_saved_reels()

    # =====================================================
    # STATUS
    # =====================================================
    def status(self):

        return {
            "name": self.name,
            "connected": self.connected
        }