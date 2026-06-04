from src.app.domain.entities.order import Order


class HttpNotifier:
    def notify_order_created(self, order: Order) -> None:
        print(f"Notificación enviada para orden {order.id}")
