from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    is_active: Optional[bool] = True

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# --- Lead Schemas ---
class LeadBase(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    status: Optional[str] = "NEW"
    notes: Optional[str] = None

class LeadCreate(LeadBase):
    pass

class LeadUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None
    notes: Optional[str] = None

class Lead(LeadBase):
    id: str
    owner_id: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- Campaign Schemas ---
class CampaignBase(BaseModel):
    name: str
    type: str # INBOUND, OUTBOUND
    prompt_template: str

class CampaignCreate(CampaignBase):
    pass

class Campaign(CampaignBase):
    id: str
    owner_id: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# --- Call Schemas ---
class CallBase(BaseModel):
    sid: str
    direction: str
    status: str
    lead_id: Optional[str] = None
    campaign_id: Optional[str] = None

class CallCreate(CallBase):
    pass

class Call(CallBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True
