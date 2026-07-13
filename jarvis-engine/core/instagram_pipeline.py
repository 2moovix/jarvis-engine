import uuid
from datetime import datetime


class InstagramPipelineV3:

    def __init__(self, registry, memory_graph, orchestrator=None):

        self.registry = registry
        self.graph = memory_graph
        self.orchestrator = orchestrator

    # =====================================================
    # MAIN INGESTION ENGINE
    # =====================================================
    def ingest_reels(self, connector_name="instagram"):

        print("\n🌐 INSTAGRAM PIPELINE V3 → VISION MODE ACTIVE")

        connector = self.registry.get(connector_name)

        if not connector:
            return {"status": "failed", "error": "connector_missing"}

        if not getattr(connector, "connected", False):
            connector.connect()

        reels = connector.get_saved_reels()

        events = []

        for reel in reels:

            # =================================================
            # 1. VISION ANALYSIS LAYER
            # =================================================
            vision = self._vision_analysis(reel)

            # =================================================
            # 2. CONTENT INTELLIGENCE
            # =================================================
            intelligence = self._intelligence(reel)

            # =================================================
            # 3. MEMORY EVENT CREATION
            # =================================================
            event = {
                "id": str(uuid.uuid4()),
                "source": "instagram",
                "type": "reel_v3",
                "raw": reel,
                "vision": vision,
                "intelligence": intelligence,
                "score": intelligence["score"],
                "tags": intelligence["tags"],
                "timestamp": datetime.now().isoformat()
            }

            # =================================================
            # 4. MEMORY GRAPH INJECTION
            # =================================================
            node_id = self.graph.add_node("instagram_v3", event)

            # =================================================
            # 5. CROSS IMPACT SYSTEM
            # =================================================
            self._cross_impact(event)

            events.append(event)

        return {
            "status": "success",
            "count": len(events),
            "events": events
        }

    # =====================================================
    # VISION ANALYSIS (STRUCTURED HUMAN-LIKE UNDERSTANDING)
    # =====================================================
    def _vision_analysis(self, reel):

        text = str(reel).lower()

        return {
            "hook": "strong" if any(x in text for x in ["how", "secret", "learn", "hack"]) else "weak",
            "format": "short_form_video",
            "intent": (
                "education" if "tutorial" in text else
                "entertainment" if "fun" in text else
                "unknown"
            ),
            "structure": {
                "has_hook": True,
                "has_value": "ai" in text or "code" in text,
                "has_cta": "follow" in text or "link" in text
            }
        }

    # =====================================================
    # INTELLIGENCE ENGINE
    # =====================================================
    def _intelligence(self, reel):

        text = str(reel).lower()

        score = 0.5
        tags = []

        if "ai" in text:
            score += 0.3
            tags.append("ai")

        if "automation" in text:
            score += 0.2
            tags.append("automation")

        if "python" in text:
            score += 0.2
            tags.append("coding")

        if "business" in text:
            score += 0.15
            tags.append("business")

        if "how to" in text:
            score += 0.1
            tags.append("learning_hook")

        return {
            "score": min(score, 1.0),
            "tags": tags
        }

    # =====================================================
    # CROSS IMPACT SYSTEM (IMPORTANT)
    # =====================================================
    def _cross_impact(self, event):

        tags = event.get("tags", [])

        # AI CONTENT IMPACT
        if "ai" in tags:

            print("🧠 AI content → boosting GitHub exploration")

            if self.orchestrator:
                self.orchestrator.execute({
                    "request": "explore_ai_research",
                    "decision": "github"
                })

        # CODING CONTENT IMPACT
        if "coding" in tags:

            print("💻 Coding content → activating code intelligence")

            if self.orchestrator:
                self.orchestrator.execute({
                    "request": "code_insight",
                    "decision": "github"
                })

        # BUSINESS CONTENT IMPACT
        if "business" in tags:

            print("📊 Business content → planner boost")

            if self.orchestrator:
                self.orchestrator.execute({
                    "request": "business_analysis",
                    "decision": "planner"
                })