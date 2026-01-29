from fastapi import APIRouter, Request, WebSocket, WebSocketDisconnect, Response
from fastapi.responses import HTMLResponse
import logging

router = APIRouter(prefix="/voice", tags=["voice"])

logger = logging.getLogger("uvicorn")

@router.post("/incoming")
async def incoming_call(request: Request):
    """
    Handle incoming calls from Twilio.
    Returns TwiML to connect to the Media Stream WebSocket.
    """
    form_data = await request.form()
    logger.info(f"Incoming call: {form_data}")
    
    # Simple TwiML to start a media stream
    # Replace 'wss://...' with your actual wss endpoint (ngrok)
    # For now returning a basic text response
    twiml_response = """
    <Response>
        <Say>Welcome to the AI Calling MVP. Connecting you to the assistant.</Say>
        <Connect>
            <Stream url="wss://{host}/voice/stream" />
        </Connect>
    </Response>
    """
    host = request.headers.get("host")
    return Response(content=twiml_response.format(host=host), media_type="application/xml")

@router.post("/outbound-twiml")
async def outbound_twiml(request: Request):
    """
    TwiML for outbound calls initiated by the system.
    """
    host = request.headers.get("host")
    twiml_response = """
    <Response>
        <Say>This is an automated call from your AI Assistant.</Say>
        <Connect>
            <Stream url="wss://{host}/voice/stream" />
        </Connect>
    </Response>
    """
    return Response(content=twiml_response.format(host=host), media_type="application/xml")

@router.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    """
    Handle the Media Stream from Twilio.
    This is where the OpenAI Realtime API integration happens.
    """
    await websocket.accept()
    logger.info("WebSocket connection accepted")
    try:
        while True:
            # Receive audio/events from Twilio
            data = await websocket.receive_text()
            # logger.info(f"Received data: {data[:50]}...") # Log partial data
            
            # TODO: Parse Twilio 'media' event
            # TODO: Send audio to OpenAI (or mock response)
            
            # Mock echoing back or doing nothing for now to keep connection alive
            pass
            
    except WebSocketDisconnect:
        logger.info("WebSocket disconnected")
