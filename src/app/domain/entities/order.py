from dataclasses import dataclass


@dataclass
class Order:
    id: int | None
    user_id: int
    amount: float

    @staticmethod
    def create(user_id: int, amount: float) -> "Order":
        if amount <= 0:
            raise ValueError("Amount must be positive")

        return Order(
            id=None,
            user_id=user_id,
            amount=amount,
        )
