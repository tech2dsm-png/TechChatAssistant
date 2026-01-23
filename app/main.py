import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.core.config import settings
from app.api.v1 import chat  # Import your chat route

# 1. Initialize the FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# 2. CORS Settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Updated Root Route: This now shows your actual Chat UI
@app.get("/")
async def root():
    # This finds the chat.html in your frontend folder
    frontend_path = os.path.join(os.getcwd(), "frontend", "chat.html")
    return FileResponse(frontend_path)

# 4. Link your chat logic
# This connects the frontend to your Groq AI brain
app.include_router(chat.router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    # This starts the server on http://127.0.0.1:8000
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)