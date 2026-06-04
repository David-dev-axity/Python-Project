from src.app.domain.entities.order import Order
from src.app.domain.ports.order_repository import OrderRepository
from src.app.domain.pricing_strategy import PricingStrategy


class CreateOrder:
    def __init__(
        self,
        repository: OrderRepository,
        pricing_strategy: PricingStrategy,
    ):
        self.repository = repository
        self.pricing_strategy = pricing_strategy

    def execute(self, amount: float, user_id: int) -> Order:
        order = Order(amount=amount, user_id=user_id)
        order.validate()

        final_amount = self.pricing_strategy.calculate(order.amount)
        order.amount = final_amount

        return self.repository.save(order)
