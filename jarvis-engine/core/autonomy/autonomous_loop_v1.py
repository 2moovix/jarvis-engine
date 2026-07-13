import time
from datetime import datetime


class AutonomousLoopV1:

    def __init__(self, system_core, orchestrator, max_cycles=5, delay=1):

        self.core = system_core
        self.orchestrator = orchestrator

        self.max_cycles = max_cycles
        self.delay = delay

        self.running = False

    # =====================================================
    # MAIN LOOP
    # =====================================================
    def run(self, initial_task: dict):

        print("\n🤖 AUTONOMOUS LOOP V1 STARTED")

        self.running = True

        task = initial_task

        for cycle in range(self.max_cycles):

            print(f"\n🔁 CYCLE {cycle + 1}/{self.max_cycles}")

            try:

                # =================================================
                # 1. EXECUTION VIA ORCHESTRATOR
                # =================================================
                result = self.orchestrator.execute(task)

                print("\n📦 RESULT:", result.get("status"))

                # =================================================
                # 2. STOP CONDITIONS
                # =================================================
                if result.get("status") == "blocked":

                    print("⛔ STOP: BLOCKED ACTION")
                    break

                if result.get("status") == "completed" and result.get("score", 0) > 0.8:

                    print("✅ SUCCESS THRESHOLD REACHED")
                    break

                # =================================================
                # 3. FEEDBACK LOOP (SELF-IMPROVEMENT INPUT)
                # =================================================
                task = self._build_next_task(task, result)

                # =================================================
                # 4. DELAY (SAFETY)
                # =================================================
                time.sleep(self.delay)

            except Exception as e:

                print("❌ LOOP ERROR:", e)

                break

        self.running = False

        print("\n🧠 AUTONOMOUS LOOP STOPPED")

        return {
            "status": "finished",
            "cycles": cycle + 1,
            "last_task": task
        }

    # =====================================================
    # TASK EVOLUTION ENGINE
    # =====================================================
    def _build_next_task(self, task, result):

        new_task = dict(task)

        new_task["previous_result"] = result
        new_task["timestamp"] = datetime.now().isoformat()

        # simple adaptation logic (V1)

        if result.get("score", 0) < 0.5:

            new_task["task"] = task.get("task") + " (retry + improve)"

        else:

            new_task["task"] = task.get("task")

        return new_task