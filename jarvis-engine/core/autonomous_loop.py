import time
from datetime import datetime


class AutonomousLoop:

    def __init__(self, brain, orchestrator, registry, memory):

        self.brain = brain
        self.orchestrator = orchestrator
        self.registry = registry
        self.memory = memory

        self.running = False

    # ==========================================
    # START LOOP
    # ==========================================
    def start(self, interval=10):

        print("🚀 Autonomous Loop STARTED")

        self.running = True

        while self.running:

            try:

                print("\n🔁 LOOP CYCLE:", datetime.now().isoformat())

                # 1. GET CONTEXT
                context = self._build_context()

                # 2. BRAIN DECISION
                brain_output = self.brain.process(context)

                # 3. EXECUTE ACTIONS
                result = self.orchestrator.execute(brain_output)

                # 4. SAVE MEMORY
                self.memory.save_event({
                    "type": "autonomous_cycle",
                    "data": {
                        "context": context,
                        "brain": brain_output,
                        "result": result
                    }
                })

                print("✅ Cycle completed")

            except Exception as e:

                print("❌ Loop error:", str(e))

            time.sleep(interval)

    # ==========================================
    # STOP LOOP
    # ==========================================
    def stop(self):

        print("🛑 Autonomous Loop STOPPED")
        self.running = False

    # ==========================================
    # CONTEXT BUILDER
    # ==========================================
    def _build_context(self):

        return {
            "timestamp": datetime.now().isoformat(),
            "connectors": self.registry.status(),
            "memory": "active",
            "system_state": "running"
        }