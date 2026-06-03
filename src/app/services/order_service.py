from src.app.models.order import Order
from src.app.domain.order_repository import OrderRepository
from src.app.domain.pricing_strategy import PricingStrategy
from src.app.domain.pricing_strategies import NoDiscount


class OrderService:
    def __init__(
        self,
        repository: OrderRepository,
        pricing_strategy: PricingStrategy | None = None,
    ):
        self.repository = repository
        self.pricing_strategy = pricing_strategy or NoDiscount()

    def create_order(self, amount: float, user_id: int) -> Order:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        final_amount = self.pricing_strategy.calculate(amount)

        order = Order(amount=final_amount, user_id=user_id)
        return self.repository.save(order)

    def get_orders_by_user(self, user_id: int) -> list[Order]:
        return self.repository.get_by_user(user_id)

    def get_order_by_id(self, order_id: int, user_id: int) -> Order | None:
        return self.repository.get_by_id(order_id, user_id)

    def delete_order(self, order_id: int, user_id: int) -> Order | None:
        order = self.repository.get_by_id(order_id, user_id)
        if not order:
            return None
        self.repository.delete(order)
        return order
