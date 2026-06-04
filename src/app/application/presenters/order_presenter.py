class OrderPresenter:
    def present(self, order):
        return {
            "id": order.id,
            "user_id": order.user_id,
            "amount": order.amount,
        }
