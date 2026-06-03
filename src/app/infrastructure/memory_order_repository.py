from src.app.models.order import Order


class MemoryOrderRepository:
    def __init__(self):
        self.storage: dict[int, Order] = {}
        self.counter = 1

    def save(self, order: Order) -> Order:
        order.id = self.counter
        self.storage[self.counter] = order
        self.counter += 1
        return order

    def get_by_user(self, user_id: int) -> list[Order]:
        return [o for o in self.storage.values() if o.user_id == user_id]

    def get_by_id(self, order_id: int, user_id: int) -> Order | None:
        order = self.storage.get(order_id)
        if order and order.user_id == user_id:
            return order
        return None

    def delete(self, order: Order) -> None:
        self.storage.pop(order.id, None)
