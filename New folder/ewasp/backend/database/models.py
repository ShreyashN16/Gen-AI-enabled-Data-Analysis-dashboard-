from sqlalchemy import Column, Integer, String, Float, DateTime
from database.session import Base
import datetime

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    severity = Column(String, index=True)
    explanation = Column(String)
    affected_area = Column(String)
    financial_impact = Column(String)
    recommendation = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class RiskScore(Base):
    __tablename__ = "risk_scores"
    
    id = Column(Integer, primary_key=True, index=True)
    score = Column(Integer)
    severity = Column(String)
    confidence = Column(Float)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
