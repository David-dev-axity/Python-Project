from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.app.schemas.order import OrderCreate, OrderResponse
from src.app.db.session import get_db
from src.app.core.security import get_current_user
from src.app.services.order_service import (
    create_order,
    get_orders_by_user,
    get_order_by_id,
    delete_order,
)

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_new_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    try:
        return create_order(db, order.amount, user_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=list[OrderResponse])
def list_orders(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    return get_orders_by_user(db, user_id)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    order = get_order_by_id(db, order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.delete("/{order_id}")
def remove_order(
    order_id: int,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    order = delete_order(db, order_id, user_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}
