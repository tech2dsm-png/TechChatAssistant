import os
from app.core.config import get_llm, settings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Initialize models via the Factory
llm = get_llm()

# Embeddings remain local
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def run_sankalan_agent(user_question: str):
    # Dynamic path for the FAISS index
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
    index_path = os.path.join(base_dir, "app", "data", "faiss_index")
    
    if not os.path.exists(index_path):
        return "System Notice: Knowledge Base not found."

    try:
        # Load FAISS index
        vector_db = FAISS.load_local(index_path, embeddings, allow_dangerous_deserialization=True)
        results = vector_db.similarity_search_with_score(user_question, k=5)
        
        # Threshold: 1.0 is standard. 
        best_score = results[0][1] if results else 99.0
        
        if best_score < 1.0:
            # --- CASE 1: MATCH FOUND IN YOUR FILES ---
            context = "\n---\n".join([doc.page_content for doc, _ in results])
            
            system_prompt = (
                "You are a strict Technical Assistant. "
                "Answer the question ONLY using the provided context. "
                "If the answer is not in the context, say you do not know.\n\n"
                f"CONTEXT:\n{context}"
            )
            
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            answer = response.content if hasattr(response, 'content') else str(response)

            explore_url = "https://www.sankalandtech.com/Tutorials/sql-plsql-faq-interview/retrieving-data-sql-select-statement-interview-questions-faq.html"
            source_url = "https://www.sankalandtech.com/"
            
            # Formatted with \n for a new line
            footer = (
                f"\n\nExplore More: To browse all topics, visit our full navigation index at: {explore_url}\n"
                f"\nSource: {source_url}"
            )
            return f"{answer}{footer}"

        else:
            # --- CASE 2: GENERAL KNOWLEDGE FALLBACK (e.g., "What is SQL?") ---
            system_prompt = (
                "You are a helpful Technical Assistant. This topic is not in the local Knowledge Base. "
                "Provide a concise, one-paragraph answer using your general knowledge."
            )
            
            response = llm.invoke([("system", system_prompt), ("human", user_question)])
            answer = response.content if hasattr(response, 'content') else str(response)
            
            # Professional Fallback Links
            index_url = "https://www.sankalandtech.com/Tutorials/index.html"
            source_label = "Global Technical Knowledge"
            
            # Formatted with \n for a new line
            footer = (
                f"\n\nExplore More: To browse our official tutorials, visit: {index_url}\n"
                f"Source: {source_label}"
            )
            
            return f"{answer}{footer}"

    except Exception as e:
        print(f"Error: {e}")
        return "I encountered a technical error."