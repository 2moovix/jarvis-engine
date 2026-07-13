import json
from datetime import datetime


class MemoryGraphEngine:

    def __init__(self):

        self.graph = {
            "nodes": [],
            "edges": []
        }

    # ==========================================
    # ADD NODE
    # ==========================================
    def add_node(self, node_type, data):

        node = {
            "id": len(self.graph["nodes"]),
            "type": node_type,
            "data": data,
            "timestamp": datetime.now().isoformat()
        }

        self.graph["nodes"].append(node)

        return node["id"]

    # ==========================================
    # ADD EDGE (RELATION)
    # ==========================================
    def add_edge(self, from_id, to_id, relation):

        self.graph["edges"].append({
            "from": from_id,
            "to": to_id,
            "relation": relation
        })

    # ==========================================
    # SAVE GRAPH
    # ==========================================
    def save(self, path="memory_graph.json"):

        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.graph, f, indent=2)

        print("🧠 Memory Graph saved")