from fastapi import APIRouter
from pydantic import BaseModel
from src.app.ml.predict_service import predict

router = APIRouter(prefix="/ml", tags=["ML"])


class PredictionRequest(BaseModel):
    amount: float
    age: int


@router.post("/predict")
def predict_endpoint(request: PredictionRequest):
    result = predict([request.amount, request.age])
    return {"high_amount_prediction": result}
