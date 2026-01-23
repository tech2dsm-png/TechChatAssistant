import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load API Key (Locally from .env, on Render from Environment Variables)
load_dotenv() 

# Initialize models
# Using a 2026 stable Llama model and efficient embeddings
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def run_sankalan_agent(user_question: str):
    # USE DYNAMIC PATHS: This ensures Render can find the folder regardless of root
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    index_path = os.path.join(base_dir, "app", "data", "faiss_index")
    
    # Safety check for database
    if not os.path.exists(index_path):
        print(f"CRITICAL: Index not found at {index_path}")
        return "System Notice: Knowledge Base not found on server. Please ensure 'app/data/faiss_index' is uploaded to GitHub."

    try:
        # Load Database (allow_dangerous_deserialization is REQUIRED for FAISS .pkl files)
        vector_db = FAISS.load_local(
            index_path, 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        
        results = vector_db.similarity_search_with_score(user_question, k=3)
        best_score = results[0][1] if results else 99.0
        
        # Decision Logic: If score is low (lower = more similar in FAISS L2 distance)
        # Note: 0.6 is a strict threshold; adjust to 1.0 if it's too picky.
        if best_score < 0.6:
            sources = {os.path.basename(doc.metadata.get('source', 'Document')) for doc, _ in results}
            context = "\n---\n".join([doc.page_content for doc, _ in results])
            
            system_prompt = f"Answer strictly using this provided context:\n{context}"
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            
            source_label = ", ".join(sources)
            return f"{response.content}\n\n📍 **Source:** {source_label}"

        else:
            # Fallback to general AI knowledge
            system_prompt = "You are a helpful Technical Assistant. Answer using your general knowledge."
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            return f"{response.content}\n\n🌍 **Source:** General Knowledge (Llama 3)"

    except Exception as e:
        print(f"Error in Agent: {e}")
        return "I encountered a technical error. Please check the server logs."