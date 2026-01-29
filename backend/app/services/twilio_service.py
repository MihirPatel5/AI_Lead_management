import os
import uuid
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
BASE_URL = os.getenv("BASE_URL", "http://localhost:8001")

class TwilioService:
    def __init__(self):
        if ACCOUNT_SID and AUTH_TOKEN:
            self.client = Client(ACCOUNT_SID, AUTH_TOKEN)
        else:
            self.client = None
            print("Twilio credentials not set. Running in MOCK mode.")

    def make_call(self, to_number: str, script_context: str=None):
        """
        Initiates an outbound call.
        In production: connect to a TwiML Bin or Internal Webhook for AI Stream.
        """
        response_url = f"{BASE_URL}/voice/outbound-twiml"
        
        if self.client:
            try:
                call = self.client.calls.create(
                    to=to_number,
                    from_=PHONE_NUMBER,
                    url=response_url,
                    status_callback=f"{BASE_URL}/voice/status",
                    status_callback_event=['initiated', 'ringing', 'answered', 'completed']
                )
                return {"sid": call.sid, "status": call.status}
            except Exception as e:
                print(f"Twilio Error: {e}")
                return {"sid": f"mock-sid-{uuid.uuid4()}", "status": "failed", "error": str(e)}
        else:
            print(f"[MOCK] Calling {to_number} from {PHONE_NUMBER}...")
            unique_sid = f"mock-sid-{uuid.uuid4()}"
            return {"sid": unique_sid, "status": "failed"} # Keeping failed to test automation

twilio_service = TwilioService()
