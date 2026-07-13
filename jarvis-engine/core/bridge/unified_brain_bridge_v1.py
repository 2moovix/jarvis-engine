from datetime import datetime


class UnifiedBrainBridgeV1:

    def __init__(self, instagram_pipeline, memory_graph, obsidian_sync, orchestrator):

        self.instagram = instagram_pipeline
        self.graph = memory_graph
        self.obsidian = obsidian_sync
        self.orchestrator = orchestrator

    # =====================================================
    # MAIN SYNC LOOP (BRAIN ENTRY POINT)
    # =====================================================
    def run_sync(self):

        print("\n🧠 UNIFIED BRAIN BRIDGE V1 START")

        # =================================================
        # 1. INSTAGRAM INGESTION
        # =================================================
        insta_data = self._ingest_instagram()

        # =================================================
        # 2. MEMORY GRAPH UPDATE
        # =================================================
        memory_nodes = self._update_memory(insta_data)

        # =================================================
        # 3. OBSIDIAN SYNC
        # =================================================
        self._sync_obsidian(insta_data)

        # =================================================
        # 4. INTELLIGENCE TRIGGER
        # =================================================
        self._trigger_intelligence(insta_data)

        return {
            "status": "success",
            "instagram_items": len(insta_data or []),
            "memory_nodes": memory_nodes
        }

    # =====================================================
    # INSTAGRAM INGESTION
    # =====================================================
    def _ingest_instagram(self):

        try:
            return self.instagram.ingest_reels("instagram")["events"]
        except Exception as e:
            print("⚠️ Instagram ingest failed:", e)
            return []

    # =====================================================
    # MEMORY GRAPH UPDATE
    # =====================================================
    def _update_memory(self, insta_data):

        nodes = 0

        for item in insta_data:

            self.graph.add_node("instagram_brain_node", {
                "content": item,
                "timestamp": datetime.now().isoformat()
            })

            nodes += 1

        return nodes

    # =====================================================
    # OBSIDIAN SYNC
    # =====================================================
    def _sync_obsidian(self, insta_data):

        if not self.obsidian:
            return

        for item in insta_data:

            try:
                self.obsidian.log_event(item)
            except:
                pass

    # =====================================================
    # INTELLIGENCE TRIGGER
    # =====================================================
    def _trigger_intelligence(self, insta_data):

        for item in insta_data:

            tags = item.get("tags", [])

            if "ai" in tags:

                print("🧠 AI TRIGGER DETECTED")

                self.orchestrator.execute({
                    "request": "instagram_ai_insight",
                    "decision": "github"
                })

            if "coding" in tags:

                print("💻 CODING TRIGGER DETECTED")

                self.orchestrator.execute({
                    "request": "instagram_code_insight",
                    "decision": "github"
                })