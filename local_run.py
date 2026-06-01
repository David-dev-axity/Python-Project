from src.database import engine, Base
from src.models import User, Order, OrderItem
from src.database import SessionLocal

Base.metadata.create_all(engine)

session = SessionLocal()

# Crear usuario
user = User(name="Luis")
session.add(user)
session.commit()

# Crear orden
order = Order(user_id=user.id)
session.add(order)
session.commit()

# Agregar items
item1 = OrderItem(order_id=order.id, price=100.0)
item2 = OrderItem(order_id=order.id, price=50.0)

session.add_all([item1, item2])
session.commit()

# Actualizar usuario, busca por primary key
user = session.get(User, 1)
if user:
    user.name = "Luis Actualizado"
    session.commit()
else:
    print("Usuario no encontrado")

# Consulta usuarios
user = session.query(User).all()
for u in user:
    print(u.id, str(u.name), len(u.orders))

# Eliminar usuarios
for u in user:
    session.delete(u)
session.commit()

session.close()
