from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
import uuid
import datetime

def generate_uuid():
    return str(uuid.uuid4())

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    is_active = Column(Boolean, default=True)

    leads = relationship("Lead", back_populates="owner")
    campaigns = relationship("Campaign", back_populates="owner")

class Lead(Base):
    __tablename__ = "leads"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, index=True)
    email = Column(String, index=True, nullable=True)
    phone = Column(String, index=True, nullable=True)
    status = Column(String, default="NEW") # NEW, CONTACTED, BOOKED, LOST
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    owner_id = Column(String, ForeignKey("users.id"))

    owner = relationship("User", back_populates="leads")
    calls = relationship("Call", back_populates="lead")

class Campaign(Base):
    __tablename__ = "campaigns"

    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String)
    type = Column(String) # INBOUND, OUTBOUND
    prompt_template = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    owner_id = Column(String, ForeignKey("users.id"))

    owner = relationship("User", back_populates="campaigns")
    calls = relationship("Call", back_populates="campaign")

class Call(Base):
    __tablename__ = "calls"

    id = Column(String, primary_key=True, default=generate_uuid)
    sid = Column(String, unique=True, index=True) # Twilio Call SID
    direction = Column(String) # INBOUND, OUTBOUND
    status = Column(String) # QUEUED, RINGING, IN-PROGRESS, COMPLETED, FAILED
    recording_url = Column(String, nullable=True)
    transcript = Column(Text, nullable=True)
    duration = Column(Integer, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    lead_id = Column(String, ForeignKey("leads.id"), nullable=True)
    campaign_id = Column(String, ForeignKey("campaigns.id"), nullable=True)

    lead = relationship("Lead", back_populates="calls")
    campaign = relationship("Campaign", back_populates="calls")
