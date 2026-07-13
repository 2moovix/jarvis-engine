def register(self, connector):

    print("DEBUG CONNECTOR:", connector)
    print("HAS NAME:", hasattr(connector, "name"))

    name = getattr(connector, "name", None)

    if not name:
        raise ValueError("Connector missing 'name' attribute")

    self.connectors[name] = connector
    print(f"✅ Connector registered: {name}")