from sqlalchemy.orm import Session
from src.app.application.ports.order_repository import OrderRepository
from src.app.domain.entities.order import Order as DomainOrder
from src.app.models.order import Order as ORMOrder


class SqlOrderRepository(OrderRepository):
    def __init__(self, db: Session):
        self.db = db

    def save(self, order: DomainOrder) -> DomainOrder:
        orm_order = ORMOrder(
            user_id=order.user_id,
            amount=order.amount,
        )

        self.db.add(orm_order)
        self.db.flush()

        return DomainOrder(
            id=orm_order.id,
            user_id=orm_order.user_id,
            amount=orm_order.amount,
        )

    def get_by_user(self, user_id: int) -> list[DomainOrder]:
        orm_orders = self.db.query(ORMOrder).filter_by(user_id=user_id).all()

        return [
            DomainOrder(
                id=o.id,
                user_id=o.user_id,
                amount=o.amount,
            )
            for o in orm_orders
        ]

    def get_by_id(self, order_id: int, user_id: int) -> DomainOrder | None:
        orm_order = (
            self.db.query(ORMOrder).filter_by(id=order_id, user_id=user_id).first()
        )

        if not orm_order:
            return None

        return DomainOrder(
            id=orm_order.id,
            user_id=orm_order.user_id,
            amount=orm_order.amount,
        )

    def delete(self, order: DomainOrder) -> None:
        orm_order = self.db.query(ORMOrder).get(order.id)
        if orm_order:
            self.db.delete(orm_order)
