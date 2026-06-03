class NoDiscount:
    def calculate(self, amount: float) -> float:
        return amount


class PercentageDiscount:
    def __init__(self, percentage: float):
        self.percentage = percentage

    def calculate(self, amount: float) -> float:
        return amount * (1 - self.percentage)


class FixedDiscount:
    def __init__(self, discount: float):
        self.discount = discount

    def calculate(self, amount: float) -> float:
        return max(0, amount - self.discount)
