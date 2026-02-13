import os
from langchain_community.document_loaders import BSHTMLLoader, DirectoryLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

def build_faq_knowledge_base():
    # PATH CALCULATION
    # 1. Get the absolute path of this script (ingest.py)
    current_script_path = os.path.abspath(__file__)
    # 2. Get the directory this script is in (scripts/)
    scripts_dir = os.path.dirname(current_script_path)
    # 3. Get the parent directory (TechChatAssistant project root)
    project_root = os.path.dirname(scripts_dir)

    # Define the paths relative to the project root
    faq_path = os.path.join(project_root, "Docs", "FAQ")
    save_path = os.path.join(project_root, "app", "data", "faiss_index")

    print(f"Step 1: Loading FAQ pages from: {faq_path}...")
    
    if not os.path.exists(faq_path):
        print(f"Error: FAQ directory not found at {faq_path}")
        return

    loader = DirectoryLoader(
        faq_path, 
        glob="**/*.html", 
        loader_cls=BSHTMLLoader,
        recursive=True,
        show_progress=True
    )
    
    raw_docs = loader.load()
    
    if not raw_docs:
        print("Warning: No HTML files were loaded. Check file extensions!")
        return
        
    print(f"Success: Found {len(raw_docs)} FAQ pages.")

    # 2. Chunking
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = text_splitter.split_documents(raw_docs)
    print(f"Step 2: Created {len(chunks)} searchable pieces.")

    # 3. Embedding and Saving
    print("Step 3: Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    # Ensure save directory exists
    os.makedirs(save_path, exist_ok=True)
    vector_store.save_local(save_path)
    
    print(f"\n[DONE] Your FAQ database is built and saved at: {save_path}")

if __name__ == "__main__":
    build_faq_knowledge_base()