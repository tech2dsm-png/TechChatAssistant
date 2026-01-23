from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # --- Project Info ---
    PROJECT_NAME: str = "TechChatAssistant"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # --- API Keys (Loaded from .env) ---
    GROQ_API_KEY: str
    PINECONE_API_KEY: str
    # If you don't have a Tavily key yet, we'll set a default to prevent errors
    TAVILY_API_KEY: str = "optional_for_now" 

    # --- AI & Database Settings ---
    PINECONE_INDEX: str = "tech-docs"
    # Using Llama-3-70b via Groq for high intelligence at 0 local RAM cost
    PRIMARY_MODEL: str = "llama3-70b-8192" 
    
    # --- Config Management ---
    model_config = SettingsConfigDict(
        env_file=".env", 
        case_sensitive=True, 
        extra="ignore"
    )

@lru_cache()
def get_settings() -> Settings:
    """
    Returns a cached instance of settings. 
    Using lru_cache ensures we only read the .env file once, 
    saving CPU and RAM on your 8GB laptop.
    """
    return Settings()

# Global instance for easy import
settings = get_settings()