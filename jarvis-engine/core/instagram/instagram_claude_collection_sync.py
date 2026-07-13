import uuid
from datetime import datetime


class InstagramClaudeCollectionSync:

    def __init__(self, registry, memory_graph, obsidian_logger=None):

        self.registry = registry
        self.graph = memory_graph
        self.obsidian = obsidian_logger

    # =====================================================
    # MAIN ENTRY
    # =====================================================
    def sync_claude_collection(self):

        print("\n📦 SYNC CLAUDE CODE COLLECTION (INSTAGRAM SAVES)")

        instagram = self.registry.get("instagram")

        if not instagram:
            return {"status": "failed", "error": "instagram_connector_missing"}

        if not getattr(instagram, "connected", False):
            instagram.connect()

        # 🔥 STEP 1 — GET SAVED POSTS
        saved_posts = self._fetch_saved_posts(instagram)

        processed = []

        for post in saved_posts:

            if not self._is_claude_related(post):
                continue

            event = self._normalize(post)

            node_id = self.graph.add_node("claude_collection", event)

            if self.obsidian:
                self.obsidian.log_event(event)

            processed.append({
                "node_id": node_id,
                "event": event
            })

        return {
            "status": "success",
            "count": len(processed),
            "data": processed
        }

    # =====================================================
    # FETCH SAVED POSTS
    # =====================================================
    def _fetch_saved_posts(self, instagram):

        # dépend de ton connector réel
        if hasattr(instagram, "get_saved_posts"):
            return instagram.get_saved_posts()

        return []

    # =====================================================
    # FILTER: CLAUDE CODE CONTENT
    # =====================================================
    def _is_claude_related(self, post):

        text = str(post).lower()

        keywords = [
            "claude",
            "claude code",
            "prompt",
            "automation",
            "instagram saves",
            "obsidian",
            "workflow",
            "sync"
        ]

        return any(k in text for k in keywords)

    # =====================================================
    # NORMALIZATION
    # =====================================================
    def _normalize(self, post):

        return {
            "id": str(uuid.uuid4()),
            "source": "instagram_saves",
            "type": "claude_code_collection",
            "content": post,
            "importance": 0.9,
            "tags": ["claude", "automation", "knowledge"],
            "timestamp": datetime.now().isoformat()
        }