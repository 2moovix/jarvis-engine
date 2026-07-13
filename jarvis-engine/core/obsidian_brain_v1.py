from datetime import datetime
import uuid


class ObsidianBrainV1:

    def __init__(self, memory_graph):

        self.graph = memory_graph

    # =====================================================
    # MAIN ENTRY
    # =====================================================
    def ingest(self, event):

        print("\n🧠 OBSIDIAN BRAIN V1 → INGEST")

        node_id = self._create_node(event)

        insight = self._generate_insight(event)

        insight_id = self.graph.add_node("insight", insight)

        self.graph.add_edge(node_id, insight_id, "generates")

        decision = self._decide(insight)

        decision_id = self.graph.add_node("decision", decision)

        self.graph.add_edge(insight_id, decision_id, "triggers")

        return {
            "node": node_id,
            "insight": insight,
            "decision": decision
        }

    # =====================================================
    # NODE CREATION
    # =====================================================
    def _create_node(self, event):

        node = {
            "id": str(uuid.uuid4()),
            "type": self._detect_type(event),
            "content": event,
            "timestamp": datetime.now().isoformat()
        }

        return self.graph.add_node("obsidian_event", node)

    # =====================================================
    # TYPE DETECTION
    # =====================================================
    def _detect_type(self, event):

        text = str(event).lower()

        if "instagram" in text or "reel" in text:
            return "instagram_memory"

        if "github" in text or "commit" in text:
            return "code_memory"

        return "generic_memory"

    # =====================================================
    # INSIGHT ENGINE
    # =====================================================
    def _generate_insight(self, event):

        text = str(event).lower()

        if "ai" in text:
            return "AI-related knowledge detected"

        if "automation" in text:
            return "Automation opportunity detected"

        if "python" in text:
            return "Coding knowledge detected"

        return "Neutral information stored"

    # =====================================================
    # DECISION ENGINE
    # =====================================================
    def _decide(self, insight):

        if "AI" in insight:
            return {
                "action": "explore_ai",
                "priority": "high"
            }

        if "Automation" in insight:
            return {
                "action": "build_automation",
                "priority": "high"
            }

        if "Coding" in insight:
            return {
                "action": "code_analysis",
                "priority": "medium"
            }

        return {
            "action": "store_memory",
            "priority": "low"
        }