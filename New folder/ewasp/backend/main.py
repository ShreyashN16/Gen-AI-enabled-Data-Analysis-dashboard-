from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import upload, alerts, dashboard
from database.session import engine, Base
import database.models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-WASP API",
    description="Enterprise Early-Warning & Signal Detection Platform API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api/v1/upload", tags=["Upload"])
app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["Alerts"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])

@app.get("/")
def read_root():
    return {"status": "E-WASP API is running"}
