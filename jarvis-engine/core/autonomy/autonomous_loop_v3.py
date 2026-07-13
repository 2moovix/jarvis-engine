import time
from datetime import datetime


class AutonomousLoopV3:

    def __init__(self,
                 orchestrator,
                 pipeline=None,
                 memory_graph=None,
                 multi_agent=None,
                 sandbox=None,
                 self_improver=None,
                 interval=5):

        # =====================================================
        # CORE SYSTEMS
        # =====================================================
        self.orchestrator = orchestrator
        self.pipeline = pipeline
        self.graph = memory_graph
        self.multi_agent = multi_agent
        self.sandbox = sandbox
        self.self_improver = self_improver

        # =====================================================
        # LOOP CONFIG
        # =====================================================
        self.interval = interval
        self.running = False
        self.iteration = 0

    # =====================================================
    # START LOOP
    # =====================================================
    def start(self, initial_task=None):

        print("\n🔁 AUTONOMOUS LOOP V3 STARTED")

        self.running = True

        task = initial_task or {"task": "system_idle_analysis"}

        while self.running:

            self.iteration += 1

            print(f"\n🧠 LOOP ITERATION #{self.iteration}")

            # =================================================
            # 1. CONTEXT INGESTION (PIPELINE)
            # =================================================
            if self.pipeline:

                try:
                    self.pipeline.ingest("github", "sync")
                    self.pipeline.ingest("instagram", "analyze_feed")
                except:
                    pass

            # =================================================
            # 2. MULTI-AGENT THINKING
            # =================================================
            brain_output = None

            if self.multi_agent:

                try:
                    brain_output = self.multi_agent.run(task)
                except:
                    brain_output = {"selected_plan": "safe_execute"}

            # =================================================
            # 3. ORCHESTRATION EXECUTION
            # =================================================
            result = None

            try:

                if brain_output:
                    result = self.orchestrator.execute(brain_output)

            except Exception as e:

                result = {"status": "failed", "error": str(e)}

            # =================================================
            # 4. SANDBOX CHECK
            # =================================================
            if self.sandbox:

                try:
                    check = self.sandbox.postcheck([result])

                    if check.get("issue"):
                        print("⚠️ SANDBOX WARNING DETECTED")
                except:
                    pass

            # =================================================
            # 5. SELF IMPROVEMENT
            # =================================================
            if self.self_improver and result:

                try:
                    self.self_improver.analyze_and_improve(result)
                except:
                    pass

            # =================================================
            # 6. MEMORY GRAPH UPDATE
            # =================================================
            if self.graph:

                try:
                    self.graph.add_node("loop_iteration", {
                        "iteration": self.iteration,
                        "result": result,
                        "timestamp": datetime.now().isoformat()
                    })
                except:
                    pass

            # =================================================
            # 7. LOOP CONTROL
            # =================================================
            time.sleep(self.interval)

    # =====================================================
    # STOP LOOP
    # =====================================================
    def stop(self):

        print("\n🛑 AUTONOMOUS LOOP STOPPED")
        self.running = False