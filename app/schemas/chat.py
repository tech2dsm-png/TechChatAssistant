from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class ChatRequest(BaseModel):
    """What the website popup sends to your laptop."""
    message: str = Field(..., example="How do I reset my password?")
    # Updated: Added a default value to make it optional
    thread_id: str = Field("default", description="Unique ID to keep track of conversation history")
    user_metadata: Optional[Dict[str, Any]] = None

class ChatResponse(BaseModel):
    """What your laptop sends back to the website popup."""
    response: str
    sources: List[str] = [] 
    status: str = "success"

class StreamChunk(BaseModel):
    """Used for the 'Typing Effect' on your website."""
    content: str