from datetime import datetime
import uuid


class InstagramBridgeConnectorV2:

    def __init__(self, memory_graph=None, orchestrator=None):

        # =====================================================
        # CORE LINKS
        # =====================================================
        self.memory_graph = memory_graph
        self.orchestrator = orchestrator

    # =====================================================
    # MAIN SYNC ENGINE
    # =====================================================
    def sync(self, external_data=None):

        print("\n🔗 INSTAGRAM BRIDGE V2 → SYNC START")

        # =====================================================
        # LOAD DATA
        # =====================================================
        if not external_data:
            external_data = self._load_external_instagram_data()

        results = []

        for item in external_data:

            # =================================================
            # NORMALIZE EVENT
            # =================================================
            event = self._normalize(item)

            # =================================================
            # MEMORY GRAPH INJECTION (IMPORTANT FIX)
            # =================================================
            node_id = None

            if self.memory_graph:

                node_id = self.memory_graph.add_node(
                    "memory_event",
                    {
                        "source": "instagram_bridge_v2",
                        "data": event,
                        "importance": event.get("importance", 0.5),
                        "timestamp": datetime.now().isoformat()
                    }
                )

                # link context graph
                try:
                    self.memory_graph.add_edge(
                        "instagram_bridge",
                        node_id,
                        "generates"
                    )
                except:
                    pass

            # =================================================
            # ORCHESTRATOR TRIGGER (SAFE MODE)
            # =================================================
            if self.orchestrator and event.get("importance", 0) > 0.7:

                try:
                    self.orchestrator.execute({
                        "request": "instagram_signal",
                        "decision": "github",
                        "event": event
                    })
                except:
                    pass

            results.append({
                "node_id": node_id,
                "event": event
            })

        return {
            "status": "success",
            "count": len(results),
            "events": results
        }

    # =====================================================
    # MOCK / EXTERNAL DATA SOURCE
    # =====================================================
    def _load_external_instagram_data(self):

        print("📥 Loading Instagram external system...")

        # 🔥 MOCK DATA (remplacer par ton script réel plus tard)
        return [
            {
                "caption": "AI automation tutorial",
                "type": "reel",
                "source": "saved"
            },
            {
                "caption": "Python workflow automation",
                "type": "reel",
                "source": "saved"
            },
            {
                "caption": "Business growth strategy AI",
                "type": "reel",
                "source": "saved"
            }
        ]

    # =====================================================
    # EVENT NORMALIZATION
    # =====================================================
    def _normalize(self, item):

        text = str(item).lower()

        tags = []

        # =========================
        # TAG SYSTEM
        # =========================
        if "ai" in text:
            tags.append("ai")

        if "python" in text:
            tags.append("coding")

        if "automation" in text:
            tags.append("automation")

        if "business" in text:
            tags.append("business")

        if "tutorial" in text:
            tags.append("learning")

        # =========================
        # IMPORTANCE SCORE
        # =========================
        importance = self._score(text)

        return {
            "id": str(uuid.uuid4()),
            "source": "instagram_bridge_v2",
            "type": item.get("type", "reel"),
            "content": item,
            "tags": tags,
            "importance": importance,
            "timestamp": datetime.now().isoformat()
        }

    # =====================================================
    # SCORING ENGINE
    # =====================================================
    def _score(self, text):

        score = 0.5

        if "ai" in text:
            score += 0.25

        if "automation" in text:
            score += 0.2

        if "python" in text:
            score += 0.15

        if "tutorial" in text:
            score += 0.1

        if "business" in text:
            score += 0.1

        return min(score, 1.0)