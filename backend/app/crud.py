from sqlalchemy.orm import Session
from . import models, schemas
import uuid

# --- Lead CRUD ---
def get_lead(db: Session, lead_id: str):
    return db.query(models.Lead).filter(models.Lead.id == lead_id).first()

def get_leads(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Lead).offset(skip).limit(limit).all()

def create_lead(db: Session, lead: schemas.LeadCreate, owner_id: str = None):
    # For MVP, if no owner_id, we just leave it null or assign to a default if we had one
    db_lead = models.Lead(
        name=lead.name,
        email=lead.email,
        phone=lead.phone,
        status=lead.status,
        notes=lead.notes,
        owner_id=owner_id
    )
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    return db_lead

def update_lead(db: Session, lead_id: str, lead_update: schemas.LeadUpdate):
    db_lead = db.query(models.Lead).filter(models.Lead.id == lead_id).first()
    if not db_lead:
        return None
    
    update_data = lead_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_lead, key, value)

    db.commit()
    db.refresh(db_lead)
    return db_lead

def delete_lead(db: Session, lead_id: str):
    db_lead = db.query(models.Lead).filter(models.Lead.id == lead_id).first()
    if db_lead:
        db.delete(db_lead)
        db.commit()
    return db_lead
