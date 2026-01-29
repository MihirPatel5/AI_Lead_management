from typing import List, Dict

class EmailService:
    def __init__(self):
        self.mock_inbox = [
            {"id": "msg_1", "from": "lead@example.com", "subject": "Interest in product", "body": "Hi, I'd like to know more.", "date": "2026-01-29T10:00:00Z"},
            {"id": "msg_2", "from": "client@test.com", "subject": "Meeting confirmation", "body": "See you tomorrow.", "date": "2026-01-28T15:30:00Z"}
        ]

    def get_inbox(self) -> List[Dict]:
        return self.mock_inbox

    def send_email(self, to_email: str, subject: str, body: str):
        print(f"[MOCK EMAIL] To: {to_email} | Subject: {subject} | Body: {body}")
        return {"id": "msg_sent_mock", "status": "sent"}

email_service = EmailService()
