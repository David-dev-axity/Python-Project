from pathlib import Path
from src.user_http_client import UserAPIClient

client = UserAPIClient("https://jsonplaceholder.typicode.com")

# Obtener usuarios
users = client.get_users()
print("Usuarios obtenidos:", len(users))

# Descargar en streaming
output_file = Path("data") / "users_api.json"
client.download_users_stream("/users", output_file)

client.close()
