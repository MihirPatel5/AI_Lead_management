from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List
from ..services.calendar_service import calendar_service

router = APIRouter(prefix="/bookings", tags=["bookings"])

class BookingRequest(BaseModel):
    lead_email: str
    date: str
    time: str

@router.get("/slots")
def get_slots(date: str = Query(..., description="Date in YYYY-MM-DD")):
    return calendar_service.get_available_slots(date)

@router.post("/book")
def create_booking(payload: BookingRequest):
    return calendar_service.create_event(payload.lead_email, payload.date, payload.time)
