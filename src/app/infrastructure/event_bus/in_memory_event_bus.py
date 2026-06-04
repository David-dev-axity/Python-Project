from src.app.infrastructure.event_bus.event_bus import EventBus


class InMemoryEventBus(EventBus):
    def __init__(self):
        self.handlers = {}

    def register(self, event_type, handler):
        self.handlers.setdefault(event_type, []).append(handler)

    def publish(self, event):
        for handler in self.handlers.get(type(event), []):
            handler(event)
