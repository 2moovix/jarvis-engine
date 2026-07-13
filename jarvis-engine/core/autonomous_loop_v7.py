from datetime import datetime
import time


class AutonomousLoopV7:

    def __init__(self, orchestrator, registry, memory_graph, interval=5):

        self.orchestrator = orchestrator
        self.registry = registry
        self.graph = memory_graph
        self.interval = interval
        self.running = False

    # =====================================================
    # START LOOP
    # =====================================================
    def start(self, brain_source):

        self.running = True
        print("\n🧠 AUTONOMOUS LOOP V7 STARTED")

        while self.running:

            try:

                cycle_input = brain_source()

                print(f"\n🔁 LOOP CYCLE → {datetime.now().isoformat()}")

                # =================================================
                # 1. ORCHESTRATION
                # =================================================
                result = self.orchestrator.execute(cycle_input)

                # =================================================
                # 2. MEMORY STORE
                # =================================================
                self.graph.add_node("cycle_result", result)

                # =================================================
                # 3. SAFE LOG
                # =================================================
                print("🧠 CYCLE COMPLETED")

            except Exception as e:

                error = {
                    "status": "loop_error",
                    "error": str(e),
                    "time": datetime.now().isoformat()
                }

                self.graph.add_node("loop_error", error)

                print("❌ LOOP ERROR:", e)

            time.sleep(self.interval)

    # =====================================================
    # STOP LOOP
    # =====================================================
    def stop(self):
        self.running = False
        print("🛑 LOOP STOPPED")