Technical Architecture
1. How we handle data (ingest.py)
To get the FAQ data ready, I used DirectoryLoader and BSHTMLLoader to pull
 content directly from the HTML files.

The Strategy: Instead of loading massive files all at once, I break the
 text into smaller 800-character pieces (chunks). I also added a 100-character
 "overlap" between these pieces. This acts as a bridge so that if a specific 
answer spans across two chunks, the context isn't lost.

The Storage: These text pieces are converted into mathematical vectors
(embeddings) and saved in a FAISS index. I chose FAISS because it’s 
incredibly fast at searching through data compared to a traditional database.

2. The Search Logic (agent.py)
When a user types a question, the system looks for the 3 most relevant pieces
 of information in our FAISS index.

The "Gatekeeper": To keep the answers accurate, I built in a score check.
 If the best match we find has a confidence score lower than 0.6, the assistant
 won't try to guess based on the documents. Instead, it switches to its 
"General Knowledge." This prevents the AI from "hallucinating" or making up 
answers based on unrelated text.

3. API & Backend (main.py & chat.py)
The backend is built with FastAPI. It’s lightweight and asynchronous, which 
means it can handle multiple chat requests at the same time without lagging.

Data Validation: I used Pydantic models to define exactly what the incoming 
data should look like. This ensures that whatever the user sends from the
 website is clean and formatted correctly before the AI even touches it.

Easy Swapping: I designed the configuration to be flexible. You can switch between a local model (like Ollama) or a cloud-based one (like Groq) just by updating a single line in the .env file. No code changes are needed.