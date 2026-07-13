from datetime import datetime
import uuid


class InstagramSavePipeline:

    def __init__(self, registry, memory_graph, obsidian_logger=None):

        self.registry = registry
        self.graph = memory_graph
        self.obsidian = obsidian_logger

    # =====================================================
    # MAIN SYNC
    # =====================================================
    def sync_saves(self, connector_name="instagram"):

        print("\n📥 INSTAGRAM SAVES → OBISIDIAN BRAIN SYNC")

        connector = self.registry.get(connector_name)

        if not connector:
            return {"status": "failed", "error": "connector_not_found"}

        if not getattr(connector, "connected", False):
            connector.connect()

        # STEP 1 — FETCH SAVES
        saves = self._fetch_saves(connector)

        enriched = []

        for save in saves:

            # STEP 2 — ENRICHMENT
            event = self._build_event(save)

            # STEP 3 — MEMORY GRAPH
            node_id = self.graph.add_node("instagram_save", event)

            # STEP 4 — OBSIDIAN SYNC
            if self.obsidian:
                self.obsidian.log_event(event)

            enriched.append(event)

        return {
            "status": "success",
            "count": len(enriched),
            "events": enriched
        }

    # =====================================================
    # FETCH SAVES (ADAPTER LAYER)
    # =====================================================
    def _fetch_saves(self, connector):

        if hasattr(connector, "get_saves"):
            return connector.get_saves()

        if hasattr(connector, "saved_posts"):
            return connector.saved_posts()

        return []

    # =====================================================
    # BUILD INTELLIGENT EVENT
    # =====================================================
    def _build_event(self, save):

        text = str(save).lower()

        return {
            "id": str(uuid.uuid4()),
            "source": "instagram",
            "type": self._detect_type(text),
            "content": save,
            "tags": self._extract_tags(text),
            "importance": self._score(text),
            "idea_potential": self._idea_score(text),
            "timestamp": datetime.now().isoformat()
        }

    # =====================================================
    # TYPE DETECTION
    # =====================================================
    def _detect_type(self, text):

        if "reel" in text:
            return "reel_save"

        if "carousel" in text:
            return "carousel_save"

        if "video" in text:
            return "video_save"

        return "post_save"

    # =====================================================
    # TAG EXTRACTION
    # =====================================================
    def _extract_tags(self, text):

        tags = []

        if "ai" in text:
            tags.append("ai")

        if "business" in text:
            tags.append("business")

        if "marketing" in text:
            tags.append("marketing")

        if "coding" in text or "python" in text:
            tags.append("coding")

        if "automation" in text:
            tags.append("automation")

        return tags

    # =====================================================
    # IMPORTANCE SCORE
    # =====================================================
    def _score(self, text):

        score = 0.5

        if "tutorial" in text:
            score += 0.2

        if "how to" in text:
            score += 0.15

        if "ai" in text:
            score += 0.15

        return min(score, 1.0)

    # =====================================================
    # IDEA SCORE (TON “OBSIDIAN BRAIN”)
    # =====================================================
    def _idea_score(self, text):

        score = 0.3

        if "build" in text:
            score += 0.3

        if "create" in text:
            score += 0.2

        if "strategy" in text:
            score += 0.2

        return min(score, 1.0)