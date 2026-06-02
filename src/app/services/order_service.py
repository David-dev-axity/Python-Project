from sqlalchemy.orm import Session
from src.app.models.order import Order


def create_order(db: Session, amount: float, user_id: int):
    if amount <= 0:
        raise ValueError("El monto no debe ser menor o igual a 0")

    db_order = Order(
        amount=amount,
        user_id=user_id,
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


def get_orders_by_user(db: Session, user_id: int):
    return db.query(Order).filter(Order.user_id == user_id).all()


def get_order_by_id(db: Session, order_id: int, user_id: int):
    return (
        db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
    )


def delete_order(db: Session, order_id: int, user_id: int):
    order = (
        db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
    )

    if order:
        db.delete(order)
        db.commit()

    return order
