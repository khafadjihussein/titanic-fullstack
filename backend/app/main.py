# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .predict import router as predict_router   # ← the leading dot is required

app = FastAPI(title="Titanic API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(predict_router, tags=["predict"])

@app.get("/health")
def health():
    return {"ok": True}
