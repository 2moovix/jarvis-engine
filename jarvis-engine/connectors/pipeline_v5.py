from datetime import datetime
import uuid


class ConnectorPipelineV5:

    def __init__(self,
                 registry,
                 memory_graph,
                 orchestrator=None,
                 multi_agent=None,
                 self_improver=None):

        self.registry = registry
        self.graph = memory_graph
        self.orchestrator = orchestrator
        self.multi_agent = multi_agent
        self.self_improver = self_improver

    # =====================================================
    # MAIN PIPELINE ENTRY
    # =====================================================
    def ingest(self, connector_name: str, action: str):

        print(f"\n🌐 PIPELINE V5 → {connector_name}::{action}")

        connector = self.registry.get(connector_name)

        if not connector:
            return {"status": "failed", "error": "connector_not_found"}

        if not getattr(connector, "connected", False):
            connector.connect()

        raw_data = getattr(connector, action)() if hasattr(connector, action) else {}

        event = self._build_event(connector_name, action, raw_data)

        node_id = self.graph.add_node("unified_event", event)

        self._route_event(event)

        return {
            "status": "success",
            "node_id": node_id,
            "event": event
        }

    # =====================================================
    # EVENT BUILDER
    # =====================================================
    def _build_event(self, source, action, data):

        return {
            "id": str(uuid.uuid4()),
            "source": source,
            "action": action,
            "payload": data,
            "type": self._detect_type(data),
            "importance": self._score(source, data),
            "tags": self._extract_tags(data),
            "timestamp": datetime.now().isoformat()
        }

    # =====================================================
    # TYPE DETECTION
    # =====================================================
    def _detect_type(self, data):

        text = str(data).lower()

        if "reel" in text:
            return "instagram_reel"

        if "commit" in text:
            return "github_commit"

        if "note" in text:
            return "obsidian_note"

        return "generic_event"

    # =====================================================
    # IMPORTANCE SCORING
    # =====================================================
    def _score(self, source, data):

        base = {
            "github": 0.9,
            "instagram": 0.7,
            "claude": 1.0,
            "obsidian": 0.8
        }

        score = base.get(source, 0.5)

        text = str(data).lower()

        if "ai" in text:
            score += 0.1

        if "error" in text:
            score += 0.1

        return min(score, 1.0)

    # =====================================================
    # TAG EXTRACTION
    # =====================================================
    def _extract_tags(self, data):

        text = str(data).lower()

        tags = []

        if "ai" in text:
            tags.append("ai")

        if "automation" in text:
            tags.append("automation")

        if "python" in text:
            tags.append("coding")

        if "business" in text:
            tags.append("business")

        return tags

    # =====================================================
    # EVENT ROUTER (BRAIN OF PIPELINE)
    # =====================================================
    def _route_event(self, event):

        print(f"⚡ Routing event → {event['type']}")

        # MEMORY ALWAYS
        self.graph.add_node("memory_event", event)

        # HIGH VALUE EVENTS → ORCHESTRATOR
        if event["importance"] > 0.8 and self.orchestrator:

            self.orchestrator.execute({
                "request": f"process_{event['type']}",
                "decision": event["source"]
            })

        # AI EVENTS → MULTI AGENT
        if "ai" in event.get("tags", []) and self.multi_agent:

            self.multi_agent.run({
                "task": "analyze_ai_event",
                "event": event
            })

        # ERROR EVENTS → SELF IMPROVER
        if "error" in str(event).lower() and self.self_improver:

            self.self_improver.analyze_and_improve(event)