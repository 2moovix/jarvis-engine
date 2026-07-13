import uuid
from collections import defaultdict


class MemoryGraphV2:

    def __init__(self):

        self.nodes = {}
        self.edges = []

        # index pour recherche rapide
        self.index = defaultdict(list)

    # =====================================================
    # ADD NODE (SMART)
    # =====================================================
    def add_node(self, node_type: str, data: dict):

        node_id = str(uuid.uuid4())

        node = {
            "id": node_id,
            "type": node_type,
            "data": data
        }

        self.nodes[node_id] = node
        self.index[node_type].append(node_id)

        return node_id

    # =====================================================
    # ADD EDGE (SEMANTIC)
    # =====================================================
    def add_edge(self, from_id: str, to_id: str, relation: str = "related_to"):

        edge = {
            "from": from_id,
            "to": to_id,
            "relation": relation
        }

        self.edges.append(edge)

        return edge

    # =====================================================
    # GET CONTEXT (BRAIN QUERY)
    # =====================================================
    def get_context(self, node_id: str, depth: int = 2):

        visited = set()
        result = []

        def dfs(nid, d):

            if d > depth or nid in visited:
                return

            visited.add(nid)

            node = self.nodes.get(nid)
            if node:
                result.append(node)

            for edge in self.edges:

                if edge["from"] == nid:
                    dfs(edge["to"], d + 1)

        dfs(node_id, 0)

        return result

    # =====================================================
    # INSIGHT GENERATION (NEW BRAIN FEATURE)
    # =====================================================
    def generate_insight(self):

        print("\n🧠 Generating insights...")

        patterns = defaultdict(int)

        # analyse relations fréquentes
        for edge in self.edges:

            key = (self._get_type(edge["from"]),
                   self._get_type(edge["to"]),
                   edge["relation"])

            patterns[key] += 1

        insights = []

        for pattern, count in patterns.items():

            if count >= 3:

                insight = {
                    "type": "insight",
                    "pattern": pattern,
                    "strength": count
                }

                node_id = self.add_node("insight", insight)

                insights.append(node_id)

        return insights

    # =====================================================
    # HELPER
    # =====================================================
    def _get_type(self, node_id):

        node = self.nodes.get(node_id)
        if not node:
            return "unknown"

        return node["type"]

    # =====================================================
    # SAVE / LOAD (BASIC)
    # =====================================================
    def save(self, path="memory_graph_v2.json"):

        import json

        with open(path, "w", encoding="utf-8") as f:

            json.dump({
                "nodes": self.nodes,
                "edges": self.edges
            }, f, indent=2)