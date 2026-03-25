# E-WASP: Enterprise Early-Warning & Signal Detection Platform

An enterprise-grade Early Warning System that detects weak signals, predicts future risks, explains causes via an Explainability Engine, and alerts decision-makers proactively. 

Unlike traditional dashboards, **E-WASP is an active intelligence platform**.

## 🧠 Core Signal Categories Monitored

The Machine Learning Pipeline evaluates 6 key business risk vectors:
1. **Demand & Sales Signals**: Volatility, growth rates, customer order trends.
2. **Cost & Financial Signals**: Operational cost growth, profit margins.
3. **Vendor & Supply Chain Signals**: Delay rates, supplier dependencies.
4. **Inventory & Operations Signals**: Turnover rates, stock shortage frequencies.
5. **Infrastructure & System Signals**: Utilization, downtime.
6. **External Environment Signals**: Weather disruption, news sentiment (via APIs).

## 🚀 System Architecture

- **Frontend**: Next.js 14, React, Tailwind CSS, Recharts, Lucide Icons. Premium enterprise aesthetics.
- **Backend / ML Foundation**: FastAPI, Python, Scikit-Learn (Isolation Forest), Prophet (Forecasting), Pandas.
- **Database**: SQLite (MVP default) / PostgreSQL compatible (via SQLAlchemy).

## ⚙️ How to Run

### Using Docker (Recommended)

To launch the complete platform (Frontend and API):

```bash
cd docker
docker-compose up --build
```

- **Frontend Dashboard**: `http://localhost:3000`
- **Backend API**: `http://localhost:8000`
- **API Documentation**: `http://localhost:8000/docs`

### Running Locally (Without Docker)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 📊 The ML Pipeline

1. **Ingestion**: Accepts user uploaded enterprise files (`.csv`, `.xlsx`).
2. **Feature Engineering**: Calculates rolling averages, trend slopes, and volatility parameters mapped against the 6 categories.
3. **Anomaly Detection**: `Isolation Forest` with `Z-score` fallback isolates outliers.
4. **Forecasting**: `Prophet` models future trend deviations (e.g., predicted operational cost vs revenue).
5. **Signal Fusion Engine**: Computes a unified Risk Score (0-100) and severity rating using integrated feature signals.
6. **Explainability Engine**: Translates complex ML outputs into human-readable action logic (e.g. *"Risk alert triggered due to 15% drop in sales growth trend combined with low inventory turnover."*)

---
*Built as a production-readyMVP for enterprise risk assessment and early warning.*
