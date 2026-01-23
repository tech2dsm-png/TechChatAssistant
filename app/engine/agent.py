import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Load API Key
load_dotenv() 

# 2. Initialize models
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0.3)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def run_sankalan_agent(user_question: str):
    index_path = "app/data/faiss_index"
    
    # Safety check for database
    if not os.path.exists(index_path):
        return "System Notice: Knowledge Base not found. Please run ingest.py."

    try:
        # 3. Load Database and Search
        vector_db = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
        results = vector_db.similarity_search_with_score(user_question, k=3)
        
        best_score = results[0][1] if results else 99.0
        
        # --- DEBUG LOG ---
        print(f"\n--- DEBUG LOG ---")
        print(f"Question: {user_question} | Score: {best_score}")

        # 4. DECISION LOGIC
        if best_score < 0.6:
            # OPTION A: FOUND IN YOUR FILES
            sources = {os.path.basename(doc.metadata.get('source', 'Tutorial')) for doc, _ in results}
            context = "\n---\n".join([doc.page_content for doc, _ in results])
            
            system_prompt = f"Answer strictly using this DATA:\n{context}"
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            
            source_label = ", ".join(sources)
            # This returns the answer with the file name
            return f"{response.content}\n\n📍 **Source:** {source_label}"

        else:
            # OPTION B: NOT IN FILES - USE GENERAL KNOWLEDGE
            system_prompt = "You are a helpful Technical Assistant. Answer using your general knowledge."
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            
            # This returns the answer with a global icon
            return f"{response.content}\n\n🌍 **Source:** General Knowledge (Llama-3)"

    except Exception as e:
        print(f"Error: {e}")
        return "I encountered an error processing your request."