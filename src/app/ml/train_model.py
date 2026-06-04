import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
from pathlib import Path

# ✅ Rutas robustas
BASE_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = BASE_DIR / "data"
MODEL_PATH = Path(__file__).resolve().parent / "model.pkl"

# ✅ 1. Cargar CSV
users = pd.read_csv(DATA_DIR / "users.csv")
orders = pd.read_csv(DATA_DIR / "orders.csv")

# ✅ 2. Unir tablas
df = orders.merge(users, left_on="user_id", right_on="id")

# ✅ 3. Crear variable objetivo (ejemplo: orden de alto monto)
df["high_amount"] = (df["amount"] > 200).astype(int)

# ✅ 4. Features
X = df[["amount", "age"]]  # ahora usamos más información
y = df["high_amount"]

# ✅ 5. Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ✅ 6. Entrenar modelo
model = RandomForestClassifier()
model.fit(X_train, y_train)

# ✅ 7. Guardar modelo
joblib.dump(model, MODEL_PATH)

print("Modelo entrenado con datos reales")
