from typing import List, Dict
from datetime import datetime, timedelta

class CalendarService:
    def __init__(self):
        pass

    def get_available_slots(self, date: str) -> List[str]:
        # Mock slots for any given date
        return ["09:00", "10:00", "14:00", "15:30"]

    def create_event(self, lead_email: str, date: str, time: str):
        print(f"[MOCK CALENDAR] Booking for {lead_email} on {date} at {time}")
        return {"id": "evt_mock_123", "status": "confirmed", "link": "http://meet.google.com/mock-link"}

calendar_service = CalendarService()
