from fastapi import FastAPI
from app.routes.predict import router as predict_router

app = FastAPI(title="ML Image API")
app.include_router(predict_router, prefix="/predict")