import pandas as pd
from src.app.db.session import SessionLocal
from src.app.models.user import User
from src.app.models.order import Order

db = SessionLocal()

users = db.query(User).all()
orders = db.query(Order).all()

users_df = pd.DataFrame([{"id": u.id, "email": u.email} for u in users])

orders_df = pd.DataFrame(
    [{"id": o.id, "user_id": o.user_id, "amount": o.amount} for o in orders]
)

users_df.to_csv("data/users.csv", index=False)
orders_df.to_csv("data/orders.csv", index=False)

db.close()

print("Exportado a CSV exitosamente")
