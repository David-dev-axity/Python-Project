from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.app.domain.pricing_strategy import PricingStrategy
from src.app.infrastructure.sql_order_repository import SqlOrderRepository
from src.app.services.order_service import OrderService
from src.app.schemas.order import OrderCreate, OrderResponse
from src.app.db.session import get_db
from src.app.core.security import get_current_user
from src.app.domain.pricing_strategies import (
    NoDiscount,
    PercentageDiscount,
    FixedDiscount,
)

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_new_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
    discount_type: str | None = None,
    discount_value: float | None = None,
):
    repository = SqlOrderRepository(db)

    strategy: PricingStrategy  # Declaración explícita

    if discount_type == "percentage" and discount_value:
        strategy = PercentageDiscount(discount_value)
    elif discount_type == "fixed" and discount_value:
        strategy = FixedDiscount(discount_value)
    else:
        strategy = NoDiscount()

    service = OrderService(repository, strategy)

    try:
        return service.create_order(order.amount, user_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[OrderResponse])
def list_orders(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    service = OrderService(repository)

    return service.get_orders_by_user(user_id)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    service = OrderService(repository)

    order = service.get_order_by_id(order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order


@router.delete("/{order_id}")
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    service = OrderService(repository)

    order = service.delete_order(order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return {"message": "Order deleted successfully"}
