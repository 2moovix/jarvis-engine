from connectors.safe_execute_connector import SafeExecuteConnector


class ConnectorRegistry:

    def __init__(self):

        self._connectors = {}

    # =====================================================
    # REGISTER CONNECTOR
    # =====================================================
    def register(self, connector):

        if not hasattr(connector, "name"):
            raise ValueError("❌ Connector must have attribute: name")

        if connector.name in self._connectors:
            print(f"⚠️ Connector already registered: {connector.name}")
            return

        self._connectors[connector.name] = connector

        print(f"✅ Connector registered: {connector.name}")

    # =====================================================
    # GET CONNECTOR
    # =====================================================
    def get(self, name: str):

        connector = self._connectors.get(name)

        if connector is None:
            print(f"⚠️ Connector not found: {name}")

        return connector

    # =====================================================
    # LIST CONNECTORS
    # =====================================================
    def list(self):

        return list(self._connectors.keys())

    # =====================================================
    # STATUS ALL CONNECTORS
    # =====================================================
    def status(self):

        status_map = {}

        for name, connector in self._connectors.items():

            try:

                if hasattr(connector, "status") and callable(connector.status):

                    status_map[name] = connector.status()

                else:

                    status_map[name] = {
                        "connected": getattr(connector, "connected", False),
                        "status": "no_status_method"
                    }

            except Exception as e:

                status_map[name] = {
                    "connected": False,
                    "error": str(e)
                }

        return status_map

    # =====================================================
    # CHECK READY STATE
    # =====================================================
    def is_ready(self, name: str):

        connector = self.get(name)

        if not connector:
            return False

        return getattr(connector, "connected", False)

    # =====================================================
    # DEBUG MODE
    # =====================================================
    def debug(self):

        print("\n🔌 JARVIS CONNECTOR REGISTRY")

        if not self._connectors:
            print("⚠️ No connectors registered")
            return

        for name, connector in self._connectors.items():

            print(
                f" - {name} | "
                f"connected: {getattr(connector, 'connected', False)} | "
                f"type: {type(connector).__name__}"
            )