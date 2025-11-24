from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import uuid
import os
import pandas as pd

router = APIRouter()

@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    try:
        dataset_id = str(uuid.uuid4())
        file_path = f"storage/datasets/{dataset_id}.csv"
        
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Verify it's a valid CSV
        try:
            df = pd.read_csv(file_path)
            columns = df.columns.tolist()
        except Exception as e:
            os.remove(file_path)
            raise HTTPException(status_code=400, detail="Invalid CSV file")
            
        return {
            "dataset_id": dataset_id,
            "filename": file.filename,
            "columns": columns,
            "rows": len(df)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{dataset_id}/columns")
async def get_dataset_columns(dataset_id: str):
    try:
        df = pd.read_csv(f"storage/datasets/{dataset_id}.csv")
        return {"columns": df.columns.tolist()}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Dataset not found")
