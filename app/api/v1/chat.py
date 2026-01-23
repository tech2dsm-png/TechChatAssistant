from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse
# 1. IMPORT YOUR REAL AGENT (The one with the local database logic)
from app.engine.agent import run_sankalan_agent 

router = APIRouter()

@router.post("/send", response_model=ChatResponse)
async def handle_chat(payload: ChatRequest):
    """
    Receives a message from the website popup and returns the Local RAG response.
    """
    try:
        # 2. Get the message from the user
        user_message = payload.message
        
        # 3. Call the Agent (This is the logic we fixed in agent.py)
        # Note: We don't use 'await' here because run_sankalan_agent is a normal function
        ai_answer = run_sankalan_agent(user_message)
        
        # 4. Return the answer to the frontend
        return ChatResponse(
            response=ai_answer,
            sources=[], # We leave this empty because the source is now inside the response text
            status="success"
        )
    except Exception as e:
        print(f"Error in handle_chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))