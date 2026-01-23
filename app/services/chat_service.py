import os
from groq import AsyncGroq
from app.core.config import settings

# Use the settings object we already have! 
# This is the "Professional" way to handle keys in FastAPI.
client = AsyncGroq(api_key=settings.GROQ_API_KEY)

async def get_chat_response(user_message: str):
    """
    Sends the user message to Llama-3 and returns the AI response.
    """
    try:
        # We use llama3-8b-8192 because it is the fastest for development
        chat_completion = await client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful Tech Assistant for SankalanAI's tutorial website. Keep answers concise."
                },
                {
                    "role": "user",
                    "content": user_message,
                }
            ],
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        # This will show a helpful error in the chat if something goes wrong
        return f"AI Assistant Error: {str(e)}"