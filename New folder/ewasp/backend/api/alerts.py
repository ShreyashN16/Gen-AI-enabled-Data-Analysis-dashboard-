from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_alerts():
    # Stub for fetching alerts from DB
    return [
        {
            "id": 1,
            "title": "Sales Slowdown Detected",
            "severity": "high",
            "explanation": "Sales slowdown due to: 15% drop in order trend, low inventory turnover.",
            "affected_area": "Demand & Sales",
            "financial_impact": "$50,000",
            "recommendation": "Adjust pricing strategy and optimize marketing spend."
        },
        {
            "id": 2,
            "title": "Vendor Dependency Risk",
            "severity": "medium",
            "explanation": "High dependency ratio combined with recent delays from Key Supplier X.",
            "affected_area": "Vendor & Supply Chain",
            "financial_impact": "$15,000",
            "recommendation": "Diversify supplier base for critical components."
        }
    ]

@router.get("/{alert_id}")
def get_alert_detail(alert_id: int):
    # Stub detail
    return {"id": alert_id, "detail": "Detailed alert info here"}
