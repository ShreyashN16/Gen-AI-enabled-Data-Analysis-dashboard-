from fastapi import APIRouter

router = APIRouter()

@router.get("/summary")
def get_dashboard_summary():
    return {
        "risk_score": 72,
        "risk_severity": "High",
        "active_alerts": 2,
        "signals_monitored": 24,
        "overall_status": "Warning",
        "recent_trend": [
            {"date": "2023-10-01", "score": 45},
            {"date": "2023-10-02", "score": 48},
            {"date": "2023-10-03", "score": 52},
            {"date": "2023-10-04", "score": 60},
            {"date": "2023-10-05", "score": 72},
        ]
    }
