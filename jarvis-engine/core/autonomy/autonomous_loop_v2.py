import time
from datetime import datetime


class AutonomousLoopV2:

    def __init__(self, system_core, orchestrator, max_cycles=6, delay=1):

        self.core = system_core
        self.orchestrator = orchestrator

        self.max_cycles = max_cycles
        self.delay = delay

        self.running = False

    # =====================================================
    # MAIN LOOP
    # =====================================================
    def run(self, initial_task: dict):

        print("\n🤖 AUTONOMOUS LOOP V2 STARTED")

        self.running = True
        task = initial_task

        last_score = 0

        for cycle in range(self.max_cycles):

            print(f"\n🔁 CYCLE {cycle + 1}/{self.max_cycles}")

            try:

                # =================================================
                # EXECUTION
                # =================================================
                result = self.orchestrator.execute(task)

                score = result.get("score", 0)

                print(f"📊 SCORE: {score}")

                # =================================================
                # STOP CONDITIONS
                # =================================================
                if result.get("status") == "blocked":

                    print("⛔ STOP BLOCKED")
                    break

                if score >= 0.85:

                    print("🎯 SUCCESS THRESHOLD REACHED")
                    break

                if cycle == self.max_cycles - 1:

                    print("🧠 MAX CYCLES REACHED")
                    break

                # =================================================
                # INTELLIGENT FEEDBACK
                # =================================================
                task = self._adapt_task(task, result, score, last_score)

                last_score = score

                time.sleep(self.delay)

            except Exception as e:

                print("❌ LOOP ERROR:", e)
                break

        self.running = False

        print("\n🧠 AUTONOMOUS LOOP V2 STOPPED")

        return {
            "status": "finished",
            "final_task": task,
            "last_score": last_score
        }

    # =====================================================
    # INTELLIGENT ADAPTATION ENGINE
    # =====================================================
    def _adapt_task(self, task, result, score, last_score):

        new_task = dict(task)

        base_task = task.get("task", "")

        # =================================================
        # FAILURE CASE
        # =================================================
        if score < 0.4:

            new_task["task"] = base_task + " + simplify + retry"

        # =================================================
        # MEDIUM CASE
        # =================================================
        elif score < 0.7:

            new_task["task"] = base_task + " + improve approach"

        # =================================================
        # GOOD BUT IMPROVABLE
        # =================================================
        else:

            new_task["task"] = base_task + " + optimize result"

        # =================================================
        # REGRESSION DETECTION
        # =================================================
        if score < last_score:

            new_task["task"] += " + fix regression"

        # =================================================
        # FEEDBACK LOOP DATA
        # =================================================
        new_task["previous_result"] = result
        new_task["timestamp"] = datetime.now().isoformat()

        return new_task