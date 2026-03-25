from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import io
import asyncio
from concurrent.futures import ThreadPoolExecutor

_executor = ThreadPoolExecutor(max_workers=8)

from data_profiler.profiler import profile_dataset
from anomaly_engine.detector import detect_anomalies
from root_cause_engine.analyzer import root_cause_analysis
from forecasting.forecast import forecast_trend
from llm_insights.insights import generate_insight
from chart_engine.recommender import recommend_charts, compute_kpis
from chat_engine.analyst import analyze_question

# ── App ────────────────────────────────────────────────────────────────────────
app = FastAPI(title="InsightForge AI", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Dataset loader ─────────────────────────────────────────────────────────────
async def load_dataset(file: UploadFile) -> pd.DataFrame:
    contents = await file.read()
    fname = (file.filename or "").lower()
    try:
        if fname.endswith(".xlsx") or fname.endswith(".xls"):
            df = pd.read_excel(io.BytesIO(contents))
        else:
            try:
                df = pd.read_csv(io.BytesIO(contents))
            except Exception:
                df = pd.read_excel(io.BytesIO(contents))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Cannot parse '{file.filename}': {e}")
    if df.empty:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    return df


# ── Health ─────────────────────────────────────────────────────────────────────
@app.get("/")
def home():
    return {"message": "InsightForge AI v2 running", "status": "ok"}


# ── /dashboard  ── MASTER ENDPOINT ────────────────────────────────────────────
@app.post("/dashboard")
async def dashboard(file: UploadFile = File(...)):
    """
    Upload a CSV/XLSX and receive everything needed to render
    a Power BI / Tableau-style dashboard:
      - profile
      - kpis  (sum, mean, min, max per numeric column)
      - charts  (6 chart types with actual x_data / y_data arrays)
      - anomalies
      - root_cause
      - forecast  (only if date column present)
      - ai_insight  (Gemini-generated paragraph)
    """
    try:
        df = await load_dataset(file)
        prof = profile_dataset(df)

        numeric_cols = prof["numeric_columns"]
        date_cols    = prof["date_columns"]

        # KPIs + Charts — fast, run synchronously
        kpis   = compute_kpis(df, prof)
        charts = recommend_charts(df, prof)

        loop = asyncio.get_event_loop()

        # ── Wrap each slow task as a thread-pool future ────────────────────
        def _anomaly():
            if not numeric_cols: return None
            try:    return detect_anomalies(df.copy(), numeric_cols[0])
            except Exception as e: return {"error": str(e)}

        def _root_cause():
            if not numeric_cols: return None
            try:    return root_cause_analysis(df.copy(), numeric_cols[0])
            except Exception as e: return {"error": str(e)}

        def _forecast():
            if not (date_cols and numeric_cols): return None
            try:    return forecast_trend(df.copy(), date_cols[0], numeric_cols[0])
            except Exception as e: return {"error": str(e)}

        def _insight():
            try:    return generate_insight({**prof, "kpis": kpis})
            except Exception as e: return f"AI insight unavailable: {e}"

        # ── Run all 4 in PARALLEL ──────────────────────────────────────────
        anomaly_result, root_result, forecast_result, ai_insight = await asyncio.gather(
            loop.run_in_executor(_executor, _anomaly),
            loop.run_in_executor(_executor, _root_cause),
            loop.run_in_executor(_executor, _forecast),
            loop.run_in_executor(_executor, _insight),
        )

        # ── Preview rows for Data Explorer tab (fast) ─────────────────────
        preview = df.head(100).fillna("").astype(str).to_dict(orient="records")

        # ── Per-column sample values for KPI sparklines (fast) ────────────
        column_samples = {
            col: [round(float(v), 2) for v in df[col].dropna().tail(30).tolist()]
            for col in numeric_cols[:6]
        }

        return {
            "profile":        prof,
            "kpis":           kpis,
            "charts":         charts,
            "anomalies":      anomaly_result,
            "root_cause":     root_result,
            "forecast":       forecast_result,
            "ai_insight":     ai_insight,
            "preview":        preview,
            "column_samples": column_samples,
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



# ── /analyze  (kept for backward compatibility) ───────────────────────────────
@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    return await dashboard(file)


# ── Individual endpoints ───────────────────────────────────────────────────────
@app.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    df = await load_dataset(file)
    return {"rows": len(df), "columns": list(df.columns), "preview": df.head(5).to_dict(orient="records")}


@app.post("/profile")
async def profile(file: UploadFile = File(...)):
    try:
        df = await load_dataset(file)
        return profile_dataset(df)
    except HTTPException: raise
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/anomalies")
async def anomalies(file: UploadFile = File(...), column: str = ""):
    try:
        df = await load_dataset(file)
        if not column:
            cols = df.select_dtypes(include=["number"]).columns.tolist()
            if not cols: raise HTTPException(400, "No numeric columns.")
            column = cols[0]
        return detect_anomalies(df, column)
    except HTTPException: raise
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/root_cause")
async def root_cause(file: UploadFile = File(...), target: str = ""):
    try:
        df = await load_dataset(file)
        prof = profile_dataset(df)
        if not target:
            if not prof["numeric_columns"]: raise HTTPException(400, "No numeric columns.")
            target = prof["numeric_columns"][0]
        return root_cause_analysis(df, target)
    except HTTPException: raise
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/forecast")
async def forecast(file: UploadFile = File(...), date_col: str = "", value_col: str = ""):
    try:
        df = await load_dataset(file)
        prof = profile_dataset(df)
        if not date_col:
            if not prof["date_columns"]: raise HTTPException(400, "No date column detected.")
            date_col = prof["date_columns"][0]
        if not value_col:
            if not prof["numeric_columns"]: raise HTTPException(400, "No numeric column detected.")
            value_col = prof["numeric_columns"][0]
        return forecast_trend(df, date_col, value_col)
    except HTTPException: raise
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/charts")
async def charts(file: UploadFile = File(...)):
    try:
        df = await load_dataset(file)
        prof = profile_dataset(df)
        return recommend_charts(df, prof)
    except HTTPException: raise
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/insight")
async def insight(prompt: str):
    try:
        return {"insight": generate_insight({"prompt": prompt})}
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask")
async def ask(question: str):
    try:
        return {"answer": analyze_question(question, {})}
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))
