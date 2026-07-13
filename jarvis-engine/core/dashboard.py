from datetime import datetime


class Dashboard:

    def __init__(self, engine):
        self.engine = engine

    # =====================================================
    # HEADER
    # =====================================================

    def _header(self):

        print("\n" + "=" * 70)
        print("                    🤖 JARVIS ENGINE")
        print("=" * 70)

    # =====================================================
    # CONNECTORS
    # =====================================================

    def _connectors(self):

        print("\n🌐 CONNECTORS")

        registry = self.engine.registry

        for name in registry.list():

            connector = registry.get(name)

            try:
                status = connector.status()
                icon = "🟢" if status.get("connected") else "🔴"

                print(f"{icon} {name:<15} {status}")

            except Exception as e:

                print(f"🔴 {name:<15} ERROR -> {e}")

    # =====================================================
    # MEMORY
    # =====================================================

    def _memory(self):

        print("\n🧠 MEMORY")

        graph = self.engine.memory_graph

        try:

            nodes = getattr(graph, "nodes", [])

            edges = getattr(graph, "edges", [])

            print(f"Nodes : {len(nodes)}")

            print(f"Edges : {len(edges)}")

        except:

            print("Memory unavailable")

    # =====================================================
    # LOOP
    # =====================================================

    def _loop(self):

        print("\n🔁 AUTONOMOUS LOOP")

        loop = self.engine.loop

        print(f"Running   : {loop.running}")

        print(f"Iteration : {loop.iteration}")

        print(f"Interval  : {loop.interval}s")

    # =====================================================
    # SETTINGS
    # =====================================================

    def _settings(self):

        print("\n⚙ SETTINGS")

        try:

            print(f"Safe Mode : {self.engine.orchestrator.safe is not None}")

        except:

            pass

    # =====================================================
    # FOOTER
    # =====================================================

    def _footer(self):

        print("\n")

        print(f"Time : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        print("=" * 70)

    # =====================================================
    # SHOW
    # =====================================================

    def show(self):

        self._header()

        self._connectors()

        self._memory()

        self._loop()

        self._settings()

        self._footer()

    # =====================================================
    # REFRESH
    # =====================================================

    def refresh(self):

        self.show()