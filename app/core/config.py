from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # --- Project Info ---
    PROJECT_NAME: str = "TechChatAssistant"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # --- API Keys (Loaded from .env) ---
    GROQ_API_KEY: str                     # REQUIRED for Groq
    PINECONE_API_KEY: str | None = None   # OPTIONAL, not needed for FAISS
    TAVILY_API_KEY: str = "optional_for_now"  # OPTIONAL with default

    # --- AI & Database Settings ---
    PINECONE_INDEX: str | None = None     # OPTIONAL, not needed for FAISS
    PRIMARY_MODEL: str = "llama3-70b-8192"  # Using Llama-3-70b via Groq

    # --- Config Management ---
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"  # ignores extra env variables
    )

@lru_cache()
def get_settings() -> Settings:
    """
    Returns a cached instance of settings. 
    Using lru_cache ensures we only read the .env file once, 
    saving CPU and RAM on your machine or Render.
    """
    return Settings()

# Global instance for easy import
settings = get_settings()
