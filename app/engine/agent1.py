from langchain_groq import ChatGroq
from app.tools.vector_tool import search_tutorials # This pulls from your FAISS

llm = ChatGroq(model="llama-3.1-70b-versatile", temperature=0.1)

def run_sankalan_agent(user_question: str):
    # STEP 1: Search local FAISS with scores
    # We want to see how "close" the result is to the question
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_db = FAISS.load_local("app/data/faiss_index", embeddings, allow_dangerous_deserialization=True)
    
    # similarity_search_with_score returns (doc, score)
    # Note: In FAISS, a LOWER score means more similar (distance)
    results = vector_db.similarity_search_with_score(user_question, k=2)
    
    # STEP 2: Threshold Check (The "Fallback" trigger)
    # Typically, a score below 0.6 or 0.7 means a good match
    best_score = results[0][1] if results else 2.0
    
    if best_score < 0.6:
        print(f"--- LOCAL DATA FOUND (Score: {best_score}) ---")
        context = "\n".join([doc.page_content for doc, score in results])
        system_prompt = f"""
        Answer ONLY using this local context:
        {context}
        """
    else:
        print(f"--- NO LOCAL DATA (Score: {best_score}). FALLING BACK TO LLM KNOWLEDGE ---")
        system_prompt = "You are a general technical assistant. Answer the question based on your general knowledge."

    # STEP 3: Execute Call
    response = llm.invoke([
        ("system", system_prompt),
        ("human", user_question)
    ])
    
    return response.content