class SimpleRegistry:
    def __init__(self):
        self.connectors = {}

    def get(self, name):
        return self.connectors.get(name)