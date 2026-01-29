from fastapi import APIRouter, HTTPException, Body
from typing import List
from pydantic import BaseModel
from ..services.email_service import email_service

router = APIRouter(prefix="/email", tags=["email"])

class EmailSendRequest(BaseModel):
    to_email: str
    subject: str
    body: str

@router.get("/inbox")
def get_inbox():
    return email_service.get_inbox()

@router.post("/send")
def send_email(payload: EmailSendRequest):
    return email_service.send_email(payload.to_email, payload.subject, payload.body)
