from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import pandas as pd
import json
from app.services.data_analyzer import DataAnalyzer
from app.services.model_trainer import ModelTrainer
import uuid
from datetime import datetime

router = APIRouter()

class TrainingRequest(BaseModel):
    dataset_id: str
    target_column: str

class TrainingResponse(BaseModel):
    model_id: str
    results: list
    best_model: dict
    analysis: dict

@router.post("/start", response_model=TrainingResponse)
async def start_training(request: TrainingRequest):
    """Start AutoML training process"""
    try:
        # Load dataset
        df = pd.read_csv(f"storage/datasets/{request.dataset_id}.csv")
        
        # Analyze data
        analyzer = DataAnalyzer(df)
        analysis = analyzer.analyze(request.target_column)
        
        # Prepare data
        X = df.drop(columns=[request.target_column])
        y = df[request.target_column]
        
        # Handle categorical features
        for col in X.select_dtypes(include=['object']).columns:
            X[col] = pd.Categorical(X[col]).codes
        
        # Train models
        trainer = ModelTrainer(analysis['problem_type'])
        results = trainer.train_all_models(X, y)
        
        # Save model
        model_id = str(uuid.uuid4())
        model_path = trainer.save_best_model(model_id, X, y)
        
        # Save metadata
        metadata = {
            "model_id": model_id,
            "dataset_id": request.dataset_id,
            "target_column": request.target_column,
            "problem_type": analysis['problem_type'],
            "results": results,
            "best_model": trainer.best_model,
            "created_at": datetime.now().isoformat()
        }
        
        with open(f"storage/metadata/{model_id}.json", 'w') as f:
            json.dump(metadata, f, indent=2)
        
        return TrainingResponse(
            model_id=model_id,
            results=results,
            best_model=trainer.best_model,
            analysis=analysis
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
