from abc import ABC, abstractmethod


class EventBus(ABC):
    @abstractmethod
    def publish(self, event) -> None:
        pass
