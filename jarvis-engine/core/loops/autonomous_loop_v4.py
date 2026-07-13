import time
from datetime import datetime


class AutonomousLoopV4:

    def __init__(self,
                 orchestrator,
                 instagram_pipeline,
                 memory_graph,
                 obsidian_logger=None,
                 interval=300):

        # =========================
        # CORE SYSTEM
        # =========================
        self.orchestrator = orchestrator
        self.instagram = instagram_pipeline
        self.graph = memory_graph
        self.obsidian = obsidian_logger

        # =========================
        # LOOP CONTROL
        # =========================
        self.interval = interval
        self.running = False
        self.iteration = 0

    # =========================
    # START LOOP
    # =========================
    def start(self):

        print("\n🔁 AUTONOMOUS LOOP V4 (INSTAGRAM → OBSIDIAN BRAIN MODE)")

        self.running = True

        while self.running:

            self.iteration += 1
            print(f"\n🧠 ITERATION #{self.iteration}")

            # =================================================
            # 1. INSTAGRAM INGESTION (FROM YOUR PDF SYSTEM)
            # =================================================
            try:
                instagram_data = self.instagram.ingest_reels("instagram")
            except:
                instagram_data = None

            # =================================================
            # 2. MEMORY GRAPH UPDATE
            # =================================================
            event_id = self.graph.add_node("instagram_batch", {
                "iteration": self.iteration,
                "data": instagram_data,
                "timestamp": datetime.now().isoformat()
            })

            # =================================================
            # 3. OBSIDIAN SYNC (IMPORTANT FROM YOUR PDF)
            # =================================================
            if self.obsidian and instagram_data:
                try:
                    self.obsidian.log_event(instagram_data)
                except:
                    pass

            # =================================================
            # 4. DECISION MAKING (LIGHT ORCHESTRATION)
            # =================================================
            brain_output = self._decide(instagram_data)

            # =================================================
            # 5. EXECUTION VIA ORCHESTRATOR
            # =================================================
            result = None

            try:
                result = self.orchestrator.execute(brain_output)
            except Exception as e:
                result = {"status": "failed", "error": str(e)}

            # =================================================
            # 6. FEEDBACK LOOP MEMORY
            # =================================================
            self.graph.add_node("loop_result", {
                "input": instagram_data,
                "brain": brain_output,
                "result": result,
                "time": datetime.now().isoformat()
            })

            # =================================================
            # 7. SLEEP (2x DAILY SYNC LOGIC FROM PDF → ADAPTED)
            # =================================================
            time.sleep(self.interval)

    # =========================
    # SIMPLE DECISION ENGINE
    # =========================
    def _decide(self, instagram_data):

        if not instagram_data:
            return {
                "request": "idle_system_check",
                "decision": "memory"
            }

        # 🔥 SI CONTENU IMPORTANT
        if isinstance(instagram_data, dict):
            if instagram_data.get("count", 0) > 0:
                return {
                    "request": "process_instagram_content",
                    "decision": "github"
                }

        return {
            "request": "system_idle_analysis",
            "decision": "memory"
        }

    # =========================
    # STOP LOOP
    # =========================
    def stop(self):

        print("\n🛑 AUTONOMOUS LOOP STOPPED")
        self.running = False