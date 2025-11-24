from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pickle
import pandas as pd
import numpy as np

router = APIRouter()

class PredictionRequest(BaseModel):
    model_id: str
    data: dict  # Key-value pairs matching features

@router.post("/predict")
async def predict(request: PredictionRequest):
    try:
        # Load model
        model_path = f"storage/models/{request.model_id}.pkl"
        try:
            with open(model_path, 'rb') as f:
                saved_data = pickle.load(f)
                model = saved_data['model']
                scaler = saved_data['scaler']
        except FileNotFoundError:
            raise HTTPException(status_code=404, detail="Model not found")
            
        # Prepare data
        df = pd.DataFrame([request.data])
        
        # Scale data
        try:
            X_scaled = scaler.transform(df)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Data preprocessing error: {str(e)}")
            
        # Predict
        prediction = model.predict(X_scaled)
        
        return {
            "prediction": float(prediction[0]) if isinstance(prediction[0], (np.float32, np.float64)) else int(prediction[0])
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
