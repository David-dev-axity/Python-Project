from src.app.domain.events.order_created import OrderCreated


def handle_order_created(event: OrderCreated):
    print(f"Order created with id {event.order_id}")
