from sqlalchemy.orm import Session
from src.app.models.order import Order


class SqlOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, order: Order) -> Order:
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get_by_user(self, user_id: int) -> list[Order]:
        return self.db.query(Order).filter(Order.user_id == user_id).all()

    def get_by_id(self, order_id: int, user_id: int) -> Order | None:
        return (
            self.db.query(Order)
            .filter(Order.id == order_id, Order.user_id == user_id)
            .first()
        )

    def delete(self, order: Order) -> None:
        self.db.delete(order)
        self.db.commit()
