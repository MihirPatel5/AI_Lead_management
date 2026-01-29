from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models
from ..database import get_db

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/stats")
def get_dashboard_stats(db: Session = Depends(get_db)):
    # Leads Count
    total_leads = db.query(models.Lead).count()
    leads_by_status = db.query(models.Lead.status, func.count(models.Lead.status)).group_by(models.Lead.status).all()
    
    # Calls Count
    total_calls = db.query(models.Call).count()
    calls_by_status = db.query(models.Call.status, func.count(models.Call.status)).group_by(models.Call.status).all()
    
    return {
        "overview": {
            "total_leads": total_leads,
            "total_calls": total_calls
        },
        "lead_distribution": {status: count for status, count in leads_by_status},
        "call_outcomes": {status: count for status, count in calls_by_status}
    }
