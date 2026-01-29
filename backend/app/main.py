from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

from .routers import leads, campaigns, voice, email, bookings, analytics
from . import models
from .database import engine

# Create Tables (for MVP Auto-migrations)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Calling MVP API", version="0.1.0")

# CORS Setup
origins = [
    "http://localhost:3000",
    "http://localhost:3001",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3001",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(leads.router)
app.include_router(campaigns.router)
app.include_router(voice.router)
app.include_router(email.router)
app.include_router(bookings.router)
app.include_router(analytics.router)

@app.get("/health")
def read_root():
    return {"status": "ok", "service": "backend-python"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8001, reload=True)
