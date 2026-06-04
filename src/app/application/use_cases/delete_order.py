from src.app.application.ports.order_repository import OrderRepository
from src.app.domain.entities.order import Order


class DeleteOrder:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, order_id: int, user_id: int) -> Order | None:
        order = self.repository.get_by_id(order_id, user_id)
        if not order:
            return None

        self.repository.delete(order)
        return order
