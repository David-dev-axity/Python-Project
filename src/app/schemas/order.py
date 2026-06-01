from pydantic import BaseModel


class OrderCreate(BaseModel):
    amount: float


class OrderResponse(BaseModel):
    id: int
    amount: float
    user_id: int

    class Config:
        from_attributes = True
