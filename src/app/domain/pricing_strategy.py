from typing import Protocol


class PricingStrategy(Protocol):
    def calculate(self, amount: float) -> float: ...
