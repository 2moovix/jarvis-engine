from config.settings import settings

from core.connectors.connector_registry import ConnectorRegistry
from core.connector_pipeline import ConnectorPipeline
from core.orchestrator import Orchestrator
from core.memory_graph_v2 import MemoryGraphV2
from core.agents.multi_agent_system_v1 import MultiAgentSystemV1
from core.autonomous_loop_v4 import AutonomousLoopV4


class JarvisEngine:

    def __init__(self):

        print("\n🚀 JARVIS ENGINE BOOTING...\n")

        # =====================================================
        # MEMORY GRAPH
        # =====================================================
        self.memory_graph = MemoryGraphV2()

        # =====================================================
        # CONNECTOR REGISTRY
        # =====================================================
        self.registry = ConnectorRegistry()

        # =====================================================
        # PIPELINE (V5 CLEAN)
        # =====================================================
        self.pipeline = ConnectorPipeline(
            registry=self.registry,
            memory_graph=self.memory_graph
        )

        # =====================================================
        # MULTI AGENT BRAIN
        # =====================================================
        self.multi_agent = MultiAgentSystemV1(self.memory_graph)

        # =====================================================
        # ORCHESTRATOR V8 (FIXED SIGNATURE)
        # =====================================================
        self.orchestrator = Orchestrator(
            registry=self.registry,
            memory=self.memory_graph
        )

        # =====================================================
        # AUTONOMOUS LOOP V4 (FIXED INTERFACE)
        # =====================================================
        self.loop = AutonomousLoopV4(
            orchestrator=self.orchestrator,
            brain=self.multi_agent,
            memory_graph=self.memory_graph
        )

        print("✅ JARVIS ENGINE READY")

    # =====================================================
    # STATUS
    # =====================================================
    def status(self):

        return {
            "connectors": self.registry.list(),
            "memory_nodes": len(getattr(self.memory_graph, "nodes", [])),
            "loop_running": self.loop.running
        }

    # =====================================================
    # START SYSTEM
    # =====================================================
    def start(self):

        print("\n🧠 STARTING AUTONOMOUS LOOP...\n")

        self.loop.start()

    # =====================================================
    # STOP SYSTEM
    # =====================================================
    def stop(self):

        self.loop.stop()