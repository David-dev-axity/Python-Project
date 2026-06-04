from dataclasses import dataclass


@dataclass
class Order:
    amount: float
    user_id: int
    id: int | None = None

    def validate(self):
        if self.amount <= 0:
            raise ValueError("Amount must be positive")
