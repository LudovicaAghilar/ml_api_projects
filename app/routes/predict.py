from fastapi import APIRouter, UploadFile, File
from app.services.ml_service import predict

router = APIRouter()

@router.post("/")
async def make_prediction(file: UploadFile = File(...)):
    contents = await file.read()
    prediction, confidence = predict(contents)
    return {"filename": file.filename, "prediction": prediction, "confidence": confidence}