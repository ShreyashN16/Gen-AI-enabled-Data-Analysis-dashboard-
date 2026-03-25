from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
import io
from ml.pipeline import process_data

router = APIRouter()

@router.post("/")
async def upload_file(file: UploadFile = File(...)):
    if not file.filename.endswith(('.csv', '.xlsx', '.xls')):
        raise HTTPException(status_code=400, detail="Only CSV or Excel files are allowed.")
    
    try:
        contents = await file.read()
        if file.filename.endswith('.csv'):
            df = pd.read_csv(io.BytesIO(contents))
        else:
            df = pd.read_excel(io.BytesIO(contents))
            
        # Process data with ML pipeline
        results = process_data(df)
        
        return {
            "message": f"Successfully processed {file.filename}",
            "records_processed": len(df),
            "anomalies_detected": results.get("anomalies_count", 0),
            "risk_score": results.get("overall_risk_score", 0)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
