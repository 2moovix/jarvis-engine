from core.sandbox.safe_executor import SafeExecutor
from core.intelligence.memory_intelligence import MemoryIntelligence


class AutonomousDevSystem:

    def __init__(self, brain, action_engine, memory):

        self.brain = brain
        self.action_engine = action_engine

        self.memory_ai = MemoryIntelligence(memory)
        self.executor = SafeExecutor()

        self.state = {
            "tasks": [],
            "results": []
        }

    # =========================================================
    # MAIN LOOP
    # =========================================================
    def run(self, request: str):

        print("\n🚀 FINAL DEV SYSTEM START")

        # 1. MEMORY INSIGHT
        pattern = self.memory_ai.detect_pattern(request)
        similar = self.memory_ai.find_similar_tasks(request)

        print("🧠 Pattern:", pattern)

        # 2. BRAIN THINK
        brain_output = self.brain.think(request)

        # 3. EXECUTION (SAFE)
        result = self.executor.run(
            self.action_engine,
            brain_output
        )

        # 4. STORE STATE
        self.state["tasks"].append(brain_output)
        self.state["results"].append(result)

        # 5. FEEDBACK LOOP
        self._learn(request, brain_output, result)

        print("\n✅ SYSTEM COMPLETE")

        return result

    # =========================================================
    # LEARNING LOOP
    # =========================================================
    def _learn(self, request, brain_output, result):

        event = {
            "type": "autonomous_execution",
            "request": request,
            "decision": brain_output.get("decision"),
            "risk": brain_output.get("risk"),
            "result_status": result.get("status")
        }

        print("🧠 Learning from execution")

        # ici tu brancheras memory_manager.save_event(event)
        self.state["last_event"] = event