from typing import Protocol
from src.app.domain.entities.order import Order


class NotificationPort(Protocol):
    def notify_order_created(self, order: Order) -> None: ...
