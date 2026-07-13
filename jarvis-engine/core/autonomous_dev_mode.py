class AutonomousDevMode:

    def __init__(self, brain, action_engine, memory=None):

        self.brain = brain
        self.action_engine = action_engine
        self.memory = memory

        self.task_queue = []
        self.results = []

    # =========================================================
    # ENTRY POINT
    # =========================================================
    def run(self, request: str):

        print("\n🚀 AUTONOMOUS MODE START")

        # 1. INIT TASK
        task = {
            "request": request,
            "status": "processing"
        }

        self.task_queue.append(task)

        # 2. LOOP ENGINE
        while self.task_queue:

            current_task = self.task_queue.pop(0)

            result = self._process_task(current_task)

            self.results.append(result)

            # 3. OPTIONAL SELF IMPROVEMENT LOOP
            if result.get("status") == "failed":
                retry_task = self._retry_strategy(current_task, result)
                if retry_task:
                    self.task_queue.append(retry_task)

        print("\n✅ AUTONOMOUS MODE COMPLETE")

        return self.results

    # =========================================================
    # TASK PROCESSOR
    # =========================================================
    def _process_task(self, task):

        print("\n🧠 Processing:", task["request"])

        brain_output = self.brain.think(task["request"])

        risk = brain_output.get("risk", {})
        decision = brain_output.get("decision")

        # ❌ BLOCK HIGH RISK
        if risk.get("level") == "high":
            print("🛑 Blocked (high risk)")
            return {
                "status": "blocked",
                "task": task
            }

        # ⚙️ EXECUTION
        try:
            result = self.action_engine.execute(brain_output)

            return {
                "status": "success",
                "task": task,
                "result": result
            }

        except Exception as e:

            print("❌ Execution failed:", str(e))

            return {
                "status": "failed",
                "task": task,
                "error": str(e)
            }

    # =========================================================
    # RETRY STRATEGY (SELF HEALING)
    # =========================================================
    def _retry_strategy(self, task, result):

        print("🔁 Retry strategy activated")

        new_request = task["request"] + " (simplify fix)"

        return {
            "request": new_request,
            "status": "retry"
        }