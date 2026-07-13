from datetime import datetime
import uuid


class InstagramBridgeConnectorV2:

    def __init__(self, memory_graph=None, orchestrator=None):

        self.memory_graph = memory_graph
        self.orchestrator = orchestrator

    def sync(self, external_data=None):

        print("\n🔗 INSTAGRAM BRIDGE V2 → SYNC START")

        if not external_data:
            external_data = self._load_external_instagram_data()

        results = []

        for item in external_data:

            event = self._normalize(item)

            node_id = None

            if self.memory_graph:
                node_id = self.memory_graph.add_node(
                    "memory_event",
                    event
                )

            if self.orchestrator:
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

    def _load_external_instagram_data(self):

        print("📥 Loading Instagram data...")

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
            }
        ]

    def _normalize(self, item):

        text = str(item).lower()

        tags = []

        if "ai" in text:
            tags.append("ai")

        if "python" in text:
            tags.append("coding")

        if "automation" in text:
            tags.append("automation")

        return {
            "id": str(uuid.uuid4()),
            "source": "instagram_bridge_v2",
            "type": item.get("type", "reel"),
            "content": item,
            "tags": tags,
            "importance": 0.7,
            "timestamp": datetime.now().isoformat()
        }