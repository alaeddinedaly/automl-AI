from fastapi import APIRouter, HTTPException
import os
import json
import glob

router = APIRouter()

@router.get("/")
async def get_history():
    try:
        history = []
        files = glob.glob("storage/metadata/*.json")
        
        for file in files:
            with open(file, 'r') as f:
                metadata = json.load(f)
                history.append(metadata)
                
        # Sort by creation time descending
        history.sort(key=lambda x: x.get('created_at', ''), reverse=True)
        
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{model_id}")
async def get_model_details(model_id: str):
    try:
        file_path = f"storage/metadata/{model_id}.json"
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail="Model not found")
            
        with open(file_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
