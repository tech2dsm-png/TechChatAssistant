import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.core.config import settings
from app.api.v1 import chat

# -------------------------------------------------
# 1. Initialize FastAPI app
# -------------------------------------------------
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

# -------------------------------------------------
# 2. CORS Settings
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# 3. Root Route (Frontend Safe for Local + Render)
# -------------------------------------------------
@app.get("/")
async def root():
    # Absolute path to frontend/chat.html
    frontend_path = os.path.join(
        os.path.dirname(__file__),   # app/
        "..",                        # project root
        "frontend",
        "chat.html"
    )
    frontend_path = os.path.abspath(frontend_path)

    # Serve UI if exists, otherwise keep API alive
    if os.path.exists(frontend_path):
        return FileResponse(frontend_path)

    return {
        "status": "Sankalan Tech Assistant running",
        "message": "Frontend not found. API is live."
    }

# -------------------------------------------------
# 4. Health Check (recommended for Render)
# -------------------------------------------------
@app.get("/health")
def health():
    return {"status": "ok"}

# -------------------------------------------------
# 5. API Routes
# -------------------------------------------------
app.include_router(chat.router, prefix="/api/v1")

# -------------------------------------------------
# 6. Local Development Entry Point
# -------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
