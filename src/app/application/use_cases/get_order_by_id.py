from src.app.application.ports.order_repository import OrderRepository
from src.app.domain.entities.order import Order


class GetOrderById:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, order_id: int, user_id: int) -> Order | None:
        return self.repository.get_by_id(order_id, user_id)
