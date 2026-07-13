class MockConnector:

    def __init__(self):
        self.name = "mock"
        self.connected = False

    def connect(self):
        print("🧪 MockConnector connected")
        self.connected = True

    def analyze_request(self):
        return {
            "status": "success",
            "result": "mock analyze executed"
        }

    def sync(self):
        return {"status": "ok", "data": "mock sync"}

    def execute(self):
        return {"status": "ok", "data": "mock execute"}
