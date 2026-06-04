from sqlalchemy.orm import Session
from src.app.models.order import Order as OrderModel
from src.app.domain.entities.order import Order


class SqlOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def save(self, order: Order) -> Order:
        db_order = OrderModel(
            amount=order.amount,
            user_id=order.user_id,
        )
        self.db.add(db_order)
        self.db.commit()
        self.db.refresh(db_order)

        return Order(
            id=db_order.id,
            amount=db_order.amount,
            user_id=db_order.user_id,
        )

    def get_by_user(self, user_id: int) -> list[Order]:
        orders = self.db.query(OrderModel).filter(OrderModel.user_id == user_id).all()
        return [Order(id=o.id, amount=o.amount, user_id=o.user_id) for o in orders]

    def get_by_id(self, order_id: int, user_id: int) -> Order | None:
        o = (
            self.db.query(OrderModel)
            .filter(OrderModel.id == order_id, OrderModel.user_id == user_id)
            .first()
        )
        if not o:
            return None

        return Order(id=o.id, amount=o.amount, user_id=o.user_id)

    def delete(self, order: Order) -> None:
        self.db.query(OrderModel).filter(OrderModel.id == order.id).delete()
        self.db.commit()
