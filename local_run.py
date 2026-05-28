from src.user_models import User, UserIn, create_user, to_user_out

user = User(id=1, name="Ana", birth_year=1995)

print(user)
print("Edad:", user.age)

# Simula entrada externa
data = UserIn(name="Carlos", birth_year=1990)

# Convertimos a entidad de dominio
user = create_user(1, data)

# Convertimos a modelo de salida
response = to_user_out(user)

print(response.model_dump_json())
