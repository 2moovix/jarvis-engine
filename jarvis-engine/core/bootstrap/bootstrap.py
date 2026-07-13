from core.system.system_core import SystemCore

from connectors.registry.connector_registry import ConnectorRegistry
from core.memory_graph_engine import MemoryGraphEngine

from core.orchestrator import Orchestrator
from core.agents.multi_agent_system_v1 import MultiAgentSystemV1
from connectors.instagram.instagram_connector_v1 import InstagramConnectorV1

registry.register(
    InstagramConnectorV1(username="tx_wnr")
)

class Bootstrap:

    def __init__(self):
        self.core = SystemCore()

    def initialize(self):

        print("\n🚀 BOOTSTRAP INITIALIZATION")

        # =====================================================
        # REGISTRY
        # =====================================================
        registry = ConnectorRegistry()
        self.core.register("registry", registry)

        # =====================================================
        # MEMORY GRAPH
        # =====================================================
        memory_graph = MemoryGraphEngine()
        self.core.register("memory_graph", memory_graph)

        # =====================================================
        # MULTI AGENT
        # =====================================================
        multi_agent = MultiAgentSystemV1(memory_graph)
        self.core.register("multi_agent", multi_agent)

        # =====================================================
        # ORCHESTRATOR
        # =====================================================
        orchestrator = Orchestrator(
            registry=registry,
            memory=memory_graph,
            graph=memory_graph,
            multi_agent=multi_agent
        )

        self.core.register("orchestrator", orchestrator)

        print("\n✅ BOOTSTRAP COMPLETED")

        return self.core

    def start(self):
        self.core.start()

    def run(self, task: dict):

        orchestrator = self.core.get("orchestrator")

        return orchestrator.execute(task)