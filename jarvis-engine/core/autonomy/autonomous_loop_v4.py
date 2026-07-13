import time
from datetime import datetime


class AutonomousLoopV4:

    def __init__(self,
                 orchestrator,
                 pipeline=None,
                 multi_agent=None,
                 memory_graph=None,
                 sandbox=None,
                 self_improver=None,
                 interval=5):

        # =====================================================
        # CORE SYSTEMS
        # =====================================================
        self.orchestrator = orchestrator
        self.pipeline = pipeline
        self.multi_agent = multi_agent
        self.graph = memory_graph
        self.sandbox = sandbox
        self.self_improver = self_improver

        # =====================================================
        # LOOP CONTROL
        # =====================================================
        self.interval = interval
        self.running = False
        self.iteration = 0

        # =====================================================
        # DYNAMIC STATE
        # =====================================================
        self.memory_weight = 1.0
        self.instagram_weight = 1.0
        self.github_weight = 1.0

    # =====================================================
    # START LOOP
    # =====================================================
    def start(self, initial_task=None):

        print("\n🔁 AUTONOMOUS LOOP V4 STARTED (FULL COGNITIVE MODE)")

        self.running = True
        task = initial_task or {"task": "system_boot_analysis"}

        while self.running:

            self.iteration += 1

            print(f"\n🧠 LOOP V4 ITERATION #{self.iteration}")

            # =================================================
            # 1. PARALLEL INGESTION PHASE
            # =================================================
            context_data = self._ingest_all_sources()

            # =================================================
            # 2. PRIORITY ENGINE
            # =================================================
            prioritized_task = self._prioritize(task, context_data)

            # =================================================
            # 3. MULTI-AGENT THINKING
            # =================================================
            brain_output = None

            if self.multi_agent:
                try:
                    brain_output = self.multi_agent.run(prioritized_task)
                except:
                    brain_output = {"selected_plan": "safe_execute"}

            # =================================================
            # 4. ORCHESTRATION
            # =================================================
            result = None

            try:
                if brain_output:
                    result = self.orchestrator.execute(brain_output)
            except Exception as e:
                result = {"status": "failed", "error": str(e)}

            # =================================================
            # 5. MEMORY UPDATE (FEEDBACK LOOP)
            # =================================================
            if self.graph and result:
                self.graph.add_node("loop_v4_event", {
                    "iteration": self.iteration,
                    "input": prioritized_task,
                    "result": result,
                    "timestamp": datetime.now().isoformat()
                })

            # =================================================
            # 6. SELF IMPROVEMENT LOOP
            # =================================================
            if self.self_improver and result:
                try:
                    self.self_improver.analyze_and_improve(result)
                except:
                    pass

            # =================================================
            # 7. ADAPTIVE SPEED CONTROL
            # =================================================
            self._adapt_speed(result)

            time.sleep(self.interval)

    # =====================================================
    # INGEST ALL SOURCES (INSTAGRAM + GITHUB + FUTURE)
    # =====================================================
    def _ingest_all_sources(self):

        data = {
            "instagram": None,
            "github": None
        }

        # Instagram ingestion
        if self.pipeline:
            try:
                data["instagram"] = self.pipeline.ingest_reels("instagram")
            except:
                data["instagram"] = None

            try:
                self.pipeline.ingest("github", "sync")
                data["github"] = "synced"
            except:
                data["github"] = None

        return data

    # =====================================================
    # PRIORITY ENGINE
    # =====================================================
    def _prioritize(self, task, context):

        score = 0.5

        if context.get("instagram"):
            score += 0.2

        if context.get("github"):
            score += 0.2

        if "error" in str(context).lower():
            score += 0.1

        if score > 0.8:
            task["priority"] = "high"
        else:
            task["priority"] = "normal"

        task["context"] = context

        return task

    # =====================================================
    # ADAPTIVE SPEED CONTROL
    # =====================================================
    def _adapt_speed(self, result):

        if not result:
            return

        if result.get("status") == "failed":
            self.interval = min(self.interval + 1, 10)
            print("🐢 Slowing loop (errors detected)")
        else:
            self.interval = max(self.interval - 0.2, 2)
            print("⚡ Speeding up loop (stable system)")

    # =====================================================
    # STOP LOOP
    # =====================================================
    def stop(self):

        print("\n🛑 AUTONOMOUS LOOP V4 STOPPED")
        self.running = False