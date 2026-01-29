from sqlalchemy.orm import Session
from .. import models, crud

class AutomationService:
    def __init__(self):
        pass

    def run_rules(self, db: Session, trigger_type: str, data: dict):
        """
        Simple Rule Engine:
        Trigger: CALL_COMPLETED
        Rule: If call status is 'completed' -> Set Lead Status to 'CONTACTED'
        Rule: If call status is 'failed' -> Set Lead Status to 'LOST' (just as an example)
        """
        print(f"[AUTOMATION] Running rules for trigger: {trigger_type} with data: {data}")
        
        if trigger_type == "CALL_COMPLETED":
            call_status = data.get("status")
            lead_id = data.get("lead_id")
            
            if lead_id:
                lead = db.query(models.Lead).filter(models.Lead.id == lead_id).first()
                if not lead:
                    return
                
                if call_status == "completed":
                    print(f"[AUTOMATION] Rule Match: Call Completed -> Updating Lead {lead.name} to QUALIFIED")
                    lead.status = "QUALIFIED" # Assuming completed call means qualified for MVP
                
                elif call_status == "failed":
                    print(f"[AUTOMATION] Rule Match: Call Failed -> Updating Lead {lead.name} to CONTACTED (Retry)")
                    lead.status = "CONTACTED"

                db.commit()

automation_service = AutomationService()
