# =========================================================
# JARVIS OS - CLEAN BOOTSTRAP ENTRYPOINT
# VERSION: CORE + EVENT SYSTEM
# =========================================================

import traceback


from connectors.registry.connector_registry import ConnectorRegistry

from core.memory_graph_v2 import MemoryGraphV2

from core.orchestrator import Orchestrator

from core.autonomous_loop_v7 import AutonomousLoopV7


# EVENT SYSTEM

from core.events.event_bus import EventBus

from core.events.event_listener import EventListener



# =========================================================
# BOOT SEQUENCE
# =========================================================

def bootstrap_system():

    print("\n🧠 STARTING JARVIS OS\n")


    # =====================================================
    # EVENT SYSTEM
    # =====================================================

    event_bus = EventBus()

    event_listener = EventListener()



    # Connect EventBus -> Listener

    event_bus.subscribe(
        "thinking_started",
        event_listener.handle
    )

    event_bus.subscribe(
        "planning_started",
        event_listener.handle
    )

    event_bus.subscribe(
        "plan_created",
        event_listener.handle
    )

    event_bus.subscribe(
        "step_started",
        event_listener.handle
    )

    event_bus.subscribe(
        "step_completed",
        event_listener.handle
    )

    event_bus.subscribe(
        "task_completed",
        event_listener.handle
    )



    print("🧠 Event System ONLINE")



    # =====================================================
    # CORE SYSTEMS
    # =====================================================

    registry = ConnectorRegistry()

    graph = MemoryGraphV2()



    # =====================================================
    # CONNECTORS
    # =====================================================

    try:

        from connectors.instagram.connector import InstagramConnector


        ig = InstagramConnector()

        ig.connect()


        if not hasattr(ig, "name"):

            ig.name = "instagram"


        registry.register(ig)


        print("🔌 Instagram CONNECTED")


    except Exception as e:

        print(
            "⚠️ Instagram connector failed:",
            e
        )



    # =====================================================
    # ORCHESTRATOR
    # =====================================================

    try:

        orchestrator = Orchestrator(
            registry=registry
        )


        # inject event system

        orchestrator.event_bus = event_bus


        print(
            "🧠 ORCHESTRATOR V3 ONLINE"
        )


    except Exception as e:

        print(
            "❌ Orchestrator failed:",
            e
        )

        traceback.print_exc()

        return



    # =====================================================
    # AUTONOMOUS LOOP
    # =====================================================

    loop = AutonomousLoopV7(

        orchestrator=orchestrator,

        registry=registry,

        memory_graph=graph,

        interval=3

    )



    # =====================================================
    # DEFAULT BRAIN TASK
    # =====================================================

    def brain_source():

        return {

            "request":
                "analyze system state",

            "decision":
                "instagram"

        }



    # =====================================================
    # START
    # =====================================================

    try:

        loop.start(
            brain_source=brain_source
        )


    except KeyboardInterrupt:

        print(
            "\n🛑 STOP REQUESTED"
        )

        loop.stop()


    except Exception as e:

        print(
            "\n❌ FATAL ERROR:",
            e
        )

        traceback.print_exc()



# =========================================================
# MAIN
# =========================================================

if __name__ == "__main__":

    bootstrap_system()