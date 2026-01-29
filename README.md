# AI Calling & Lead Management SaaS (MVP)

A lean MVP SaaS platform for AI-driven voice calling, email management, and lead lifecycle tracking.

## Tech Stack

- **Frontend**: Next.js (React), TailwindCSS
- **Backend**: Node.js, Express, TypeScript, Prisma, PostgreSQL
- **Infrastructure**: Docker (local), AWS/Vercel (production), Twilio (Voice), OpenAI (LLM)

## Getting Started

### Prerequisites
- Node.js (v18+)
- Docker & Docker Compose
- API Keys: Twilio, OpenAI, Google Cloud

### Setup

1. **Install Dependencies**
   ```bash
   cd frontend && npm install
   cd ../backend && npm install
   ```

2. **Database Setup**
   ```bash
   # Start Postgres
   docker-compose up -d
   
   # Setup Backend (Python)
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Running the App**
   - Frontend: `cd frontend && npm run dev` (http://localhost:3000)
   - Backend: `cd backend && uvicorn app.main:app --reload --port 8000` (http://localhost:8000)

## Project Structure
- `/frontend`: Next.js application
- `/backend`: Express API server
- `/docker-compose.yml`: Local database orchestration







<!-- Phase 3: AI Calling Integration Complete (Mocked)

I have implemented the Campaign Dispatcher and Voice Webhook structure. The system can now:

Create Campaigns (Outbound sales blasts).
Dispatch Calls: Finds "NEW" leads and initiates calls (via Mock Twilio).
Track Calls: Logs call SID and Status in the database.
Verified Flow
Created Campaign "Sales Blast".
Triggered Campaign Start -> Found Lead "Verified Lead" -> Initiated Mock Call.
Mock Call Result: failed (Expected, no valid Twilio credentials).
Call Log recorded in DB.
Credentials Setup
Please see /home/ts/MIG/AI_calling/backend/.env. You need to set:

TWILIO_ACCOUNT_SID
TWILIO_AUTH_TOKEN
TWILIO_PHONE_NUMBER
OPENAI_API_KEY (for the actual Voice Brain) -->
