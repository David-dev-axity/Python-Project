from src.app.domain.entities.order import Order
from src.app.domain.events.order_created import OrderCreated


class CreateOrder:
    def __init__(self, repository, uow, event_bus):
        self.repository = repository
        self.uow = uow
        self.event_bus = event_bus

    def execute(self, amount: float, user_id: int):
        order = Order.create(user_id, amount)
        with self.uow:
            order = self.repository.save(order)
            self.uow.commit()

            assert order.id is not None

            self.event_bus.publish(OrderCreated(order.id))

            return order
