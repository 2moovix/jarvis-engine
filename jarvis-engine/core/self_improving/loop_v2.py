from datetime import datetime


class SelfImprovingLoopV2:

    def __init__(self, orchestrator, multi_agent, memory, patch_engine=None):

        self.orchestrator = orchestrator
        self.multi_agent = multi_agent
        self.memory = memory
        self.patch_engine = patch_engine

        self.history = []

    # =====================================================
    # MAIN LOOP
    # =====================================================
    def run_cycle(self, input_data: dict):

        print("\n🧠 SELF-IMPROVING LOOP V2")

        # 1. MULTI-AGENT DECISION
        decision = self.multi_agent.run(input_data)

        # 2. EXECUTION
        result = self.orchestrator.execute({
            "decision": decision["selected_plan"],
            "request": input_data.get("task", "unknown")
        })

        # 3. ANALYZE RESULT
        analysis = self._analyze(result)

        # 4. GENERATE IMPROVEMENT
        improvement = self._generate_improvement(analysis)

        # 5. APPLY PATCH (SAFE MODE)
        patch_result = self._apply_patch(improvement)

        # 6. STORE MEMORY
        self._store(input_data, decision, result, analysis, improvement)

        return {
            "decision": decision,
            "result": result,
            "analysis": analysis,
            "improvement": improvement,
            "patch": patch_result
        }

    # =====================================================
    # ANALYSIS ENGINE
    # =====================================================
    def _analyze(self, result):

        print("🔍 Analyzing execution...")

        if not result:
            return {"score": 0.0, "issue": "empty_result"}

        score = 1.0

        if isinstance(result, dict):
            if result.get("status") == "failed":
                score -= 0.5

            if "error" in str(result):
                score -= 0.3

        return {
            "score": max(score, 0.0),
            "issues": [] if score > 0.7 else ["low_quality_execution"]
        }

    # =====================================================
    # IMPROVEMENT ENGINE
    # =====================================================
    def _generate_improvement(self, analysis):

        print("🧠 Generating improvement plan...")

        if analysis["score"] > 0.8:
            return {"action": "no_change"}

        return {
            "action": "optimize_behavior",
            "suggestion": "improve decision confidence weighting"
        }

    # =====================================================
    # PATCH ENGINE (SAFE)
    # =====================================================
    def _apply_patch(self, improvement):

        if improvement["action"] == "no_change":
            return {"status": "noop"}

        print("🛠️ Applying safe patch...")

        # V2 SAFE MODE: only memory + config tuning
        if self.memory:
            self.memory.save_event({
                "type": "self_improvement",
                "data": improvement
            })

        return {
            "status": "applied_safe_patch",
            "type": improvement["action"]
        }

    # =====================================================
    # MEMORY STORAGE
    # =====================================================
    def _store(self, input_data, decision, result, analysis, improvement):

        entry = {
            "timestamp": datetime.now().isoformat(),
            "input": input_data,
            "decision": decision,
            "result": result,
            "analysis": analysis,
            "improvement": improvement
        }

        self.history.append(entry)

        if self.memory:
            self.memory.save_event({
                "type": "self_improving_v2",
                "data": entry
            })