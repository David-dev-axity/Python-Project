from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.db.session import get_db
from src.app.core.security import get_current_user

from src.app.infrastructure.repositories.sql_order_repository import (
    SqlOrderRepository,
)

from src.app.application.use_cases.create_order import CreateOrder
from src.app.application.use_cases.get_orders_by_user import GetOrdersByUser
from src.app.application.use_cases.get_order_by_id import GetOrderById
from src.app.application.use_cases.delete_order import DeleteOrder

from src.app.schemas.order import OrderCreate, OrderResponse

from src.app.domain.pricing_strategy import PricingStrategy
from src.app.domain.pricing_strategies import (
    NoDiscount,
    PercentageDiscount,
    FixedDiscount,
)

router = APIRouter(prefix="/orders", tags=["Orders"])


#  CREATE
@router.post("/", response_model=OrderResponse)
def create_new_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
    discount_type: str | None = None,
    discount_value: float | None = None,
):
    repository = SqlOrderRepository(db)

    strategy: PricingStrategy

    try:
        if discount_type == "percentage":
            if discount_value is None:
                raise HTTPException(
                    status_code=400,
                    detail="discount_value required for percentage discount",
                )
            strategy = PercentageDiscount(discount_value)

        elif discount_type == "fixed":
            if discount_value is None:
                raise HTTPException(
                    status_code=400,
                    detail="discount_value required for fixed discount",
                )
            strategy = FixedDiscount(discount_value)

        else:
            strategy = NoDiscount()

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    use_case = CreateOrder(repository, strategy)

    try:
        return use_case.execute(order.amount, user_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


#  LIST
@router.get("/", response_model=list[OrderResponse])
def list_orders(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    use_case = GetOrdersByUser(repository)

    return use_case.execute(user_id)


#  GET BY ID
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    use_case = GetOrderById(repository)

    order = use_case.execute(order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return order


#  DELETE
@router.delete("/{order_id}")
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    use_case = DeleteOrder(repository)

    order = use_case.execute(order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    return {"message": "Order deleted successfully"}
