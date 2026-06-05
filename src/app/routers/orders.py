from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.application.presenters.order_presenter import OrderPresenter
from app.db.session import get_db
from app.core.security import get_current_user

from app.infrastructure.repositories.sql_order_repository import (
    SqlOrderRepository,
)

from app.application.use_cases.create_order import CreateOrder
from app.application.use_cases.get_orders_by_user import GetOrdersByUser
from app.application.use_cases.get_order_by_id import GetOrderById
from app.application.use_cases.delete_order import DeleteOrder

from app.schemas.order import OrderCreate, OrderResponse

from app.infrastructure.uow.sqlalchemy_uow import SqlAlchemyUnitOfWork
from app.infrastructure.event_bus.in_memory_event_bus import InMemoryEventBus
from app.application.handlers.order_handlers import handle_order_created
from app.domain.events.order_created import OrderCreated

router = APIRouter(prefix="/orders", tags=["Orders"])


#  CREATE
@router.post("/", response_model=OrderResponse)
def create_new_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user),
):
    repository = SqlOrderRepository(db)
    uow = SqlAlchemyUnitOfWork(db)

    event_bus = InMemoryEventBus()
    event_bus.register(OrderCreated, handle_order_created)

    use_case = CreateOrder(repository, uow, event_bus)

    result = use_case.execute(order.amount, user_id)

    presenter = OrderPresenter()
    return presenter.present(result)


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
