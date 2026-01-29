from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, schemas, models
from ..database import get_db
from ..services.twilio_service import twilio_service

router = APIRouter(
    prefix="/campaigns",
    tags=["campaigns"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Campaign)
def create_campaign(campaign: schemas.CampaignCreate, db: Session = Depends(get_db)):
    db_campaign = models.Campaign(
        name=campaign.name,
        type=campaign.type,
        prompt_template=campaign.prompt_template
    )
    db.add(db_campaign)
    db.commit()
    db.refresh(db_campaign)
    return db_campaign

@router.get("/", response_model=List[schemas.Campaign])
def read_campaigns(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Campaign).offset(skip).limit(limit).all()

# Calls Endpoint (Placed correctly)
@router.get("/calls", response_model=List[schemas.Call])
def read_calls(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Call).offset(skip).limit(limit).all()

@router.post("/{campaign_id}/start")
def start_campaign(campaign_id: str, db: Session = Depends(get_db)):
    """
    Simulates starting a campaign by picking all NEW leads and calling them.
    """
    campaign = db.query(models.Campaign).filter(models.Campaign.id == campaign_id).first()
    if not campaign:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    leads = db.query(models.Lead).filter(models.Lead.status == "NEW").all()
    
    results = []
    for lead in leads:
        if lead.phone:
            lead.status = "CONTACTED"
            try:
                call_result = twilio_service.make_call(
                    to_number=lead.phone,
                    script_context=campaign.prompt_template
                )
                status = call_result.get("status", "failed")
                sid = call_result.get("sid", "unknown")
            except Exception as e:
                status = "failed"
                sid = "error"

            db_call = models.Call(
                sid=sid,
                direction="OUTBOUND",
                status=status,
                lead_id=lead.id,
                campaign_id=campaign.id
            )
            db.add(db_call)
            db.commit() # Commit to get ID
            
            # TRIGGER AUTOMATION
            from ..services.automation_service import automation_service
            automation_service.run_rules(db, "CALL_COMPLETED", {"status": status, "lead_id": lead.id})
            
            results.append({
                "lead": lead.name,
                "call_status": status,
                "sid": sid
            })
            
    db.commit()
    return {"message": f"Campaign started. {len(results)} calls initiated.", "details": results}

@router.delete("/{campaign_id}")
def delete_campaign(campaign_id: str, db: Session = Depends(get_db)):
    item = db.query(models.Campaign).filter(models.Campaign.id == campaign_id).first()
    if item:
        db.delete(item)
        db.commit()
    return {"ok": True}
