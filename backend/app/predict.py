import joblib
import pandas as pd
from pathlib import Path
from fastapi import APIRouter, HTTPException
from .schemas import Passenger, PredictionOut

router = APIRouter()

# predict.py -> (up one) backend/ -> model/titanic_pipeline.joblib
ARTIFACT = Path(__file__).resolve().parents[1] / "model" / "titanic_pipeline.joblib"
if not ARTIFACT.exists():
    raise FileNotFoundError(f"Model file not found at: {ARTIFACT}")

pack = joblib.load(ARTIFACT)
PIPE  = pack["pipeline"]        # must match how you saved in train.py
ORDER = pack["feature_order"]   # must match how you saved in train.py

@router.post("/predict", response_model=PredictionOut)
def predict(p: Passenger):
    d = p.model_dump()

    # light normalization to match training
    if d.get("Sex"):
        d["Sex"] = d["Sex"].strip().lower()
    if d.get("Embarked"):
        d["Embarked"] = d["Embarked"].strip().upper()

    try:
        # build DataFrame, then select + order columns safely
        X = pd.DataFrame([d])[ORDER]
        proba = float(PIPE.predict_proba(X)[0, 1])
        return {"survival_probability": proba, "survived": proba >= 0.5}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
