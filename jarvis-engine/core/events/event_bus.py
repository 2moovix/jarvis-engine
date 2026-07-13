from collections import defaultdict


class EventBus:
    """
    Central communication system for Jarvis OS.
    """

    def __init__(self):
        self._listeners = defaultdict(list)

    def subscribe(self, event_name, callback):
        """Register a listener for an event."""
        self._listeners[event_name].append(callback)

    def publish(self, event_name, data=None):
        """Publish an event to every listener."""
        print(f"[EVENT] {event_name}")

        for callback in self._listeners[event_name]:
            callback(data)