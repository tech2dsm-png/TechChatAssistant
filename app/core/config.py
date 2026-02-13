import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache

class Settings(BaseSettings):
    # --- Project Info ---
    PROJECT_NAME: str = "TechChatAssistant"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # --- Provider Switch ---
    # Set this to 'ollama' or 'groq' in your .env
    MODEL_PROVIDER: str = "ollama" 

    # --- API Keys ---
    # Optional here so the app doesn't crash if you're only using Ollama
    GROQ_API_KEY: str | None = None  
    TAVILY_API_KEY: str = "optional_for_now"

    # --- Model Selection ---
    PRIMARY_MODEL: str = "llama3-70b-8192"  # For Groq
    LOCAL_MODEL: str = "llama3.2"           # For Ollama

    # --- Config Management ---
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )

@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()

# --- The Model Factory ---
def get_llm():
    """
    Dynamically returns the correct LLM based on the .env provider.
    """
    if settings.MODEL_PROVIDER.lower() == "groq":
        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing in .env but provider is set to 'groq'")
        
        from langchain_groq import ChatGroq
        return ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model_name=settings.PRIMARY_MODEL,
            temperature=0
        )
    else:
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=settings.LOCAL_MODEL,
            temperature=0
        )