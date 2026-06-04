import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pkl"

_model = None


def get_model():
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def predict(features: list[float]) -> int:
    model = get_model()

    # 🔥 IMPORTANTE: usar las mismas columnas usadas en entrenamiento
    feature_names = model.feature_names_in_

    # Crear DataFrame con nombres correctos
    df = pd.DataFrame([features], columns=feature_names)

    prediction = model.predict(df)

    return int(prediction[0])
