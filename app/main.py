import os
import uvicorn
import logging
from typing import List, Optional, Dict, Any
from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from uuid import uuid4

# Google ADK Imports
from google.adk.sessions import DatabaseSessionService
from google.adk.runners import Runner
from google.genai import types

# Import your Orchestrator
from agents.orchestrator_agent.agent import root_agent

# === SETUP ===
load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("EduAI_Server")

# Configuration
APP_NAME = "edu_ai_platform"
SESSION_DB_URL = "sqlite+aiosqlite:///./sessions.db"

# Services
session_service = DatabaseSessionService(db_url=SESSION_DB_URL)
runner = Runner(
    agent=root_agent, 
    app_name=APP_NAME, 
    session_service=session_service
)

# === DATA MODELS (Pydantic) ===
class MessagePart(BaseModel):
    text: str

class Message(BaseModel):
    role: str = "user"
    parts: List[MessagePart]

class RunRequest(BaseModel):
    user_id: str
    session_id: str
    new_message: Message

# === FASTAPI APP ===
app = FastAPI(title="EduAI Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === ROUTES ===

@app.get("/health")
async def health_check():
    return {"status": "ok", "agent": root_agent.name}

@app.post("/sessions")
async def create_session(user_id: str = Body(..., embed=True)):
    """Creates a new persistent session for a user."""
    session_id = str(uuid4())
    logger.info(f"Creating session {session_id} for user {user_id}")
    
    session = await session_service.create_session(
        app_name=APP_NAME,
        user_id=user_id,
        session_id=session_id,
        state={"user_name": user_id, "essay_history": []} # Initialize empty history
    )
    
    return {
        "session_id": session.session_id,
        "user_id": session.user_id,
        "state": session.state
    }

@app.post("/run")
async def run_agent(payload: RunRequest):
    """
    Standard Non-Streaming Endpoint.
    Waits for the full agent thought process to complete before returning JSON.
    """
    logger.info(f"Received message from {payload.user_id} in session {payload.session_id}")

    # Convert Pydantic model to Google GenAI types
    content = types.Content(
        role=payload.new_message.role,
        parts=[types.Part(text=p.text) for p in payload.new_message.parts]
    )

    final_text = ""
    
    try:
        async for event in runner.run_async(
            user_id=payload.user_id,
            session_id=payload.session_id,
            new_message=content
        ):
            # Capture the final text response
            if event.is_final_response() and event.content and event.content.parts:
                final_text = event.content.parts[0].text
                
    except Exception as e:
        logger.error(f"Agent Execution Failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))

    return {"response": final_text}

@app.post("/stream")
async def stream_agent(payload: RunRequest):
    """
    Real-time Streaming Endpoint.
    Sends Server-Sent Events (SSE) as the agent thinks and types.
    """
    content = types.Content(
        role=payload.new_message.role,
        parts=[types.Part(text=p.text) for p in payload.new_message.parts]
    )

    async def event_generator():
        try:
            async for event in runner.run_async(
                user_id=payload.user_id,
                session_id=payload.session_id,
                new_message=content
            ):
                # If the agent is sending a partial text chunk (typing)
                if event.content and event.content.parts:
                    text_chunk = event.content.parts[0].text
                    if text_chunk:
                        yield f"{text_chunk}\n\n" # Standard SSE format
                        
        except Exception as e:
            logger.error(f"Stream Error: {e}")
            yield f"Error: {str(e)}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

# === ENTRY POINT ===
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)