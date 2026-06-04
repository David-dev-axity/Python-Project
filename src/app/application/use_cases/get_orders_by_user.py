from src.app.application.ports.order_repository import OrderRepository
from src.app.domain.entities.order import Order


class GetOrdersByUser:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def execute(self, user_id: int) -> list[Order]:
        return self.repository.get_by_user(user_id)
