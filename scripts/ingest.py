import os
from langchain_community.document_loaders import BSHTMLLoader, DirectoryLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

def build_faq_knowledge_base():
    # 1. Loading FAQ pages from Docs/FAQ
    print("Step 1: Loading FAQ pages from Docs/FAQ...")
    
    # We added 'loader_kwargs' to ensure BSHTMLLoader gets the file path
    loader = DirectoryLoader(
        'Docs/FAQ', 
        glob="**/*.html", 
        loader_cls=BSHTMLLoader,
        recursive=True,
        show_progress=True
    )
    
    raw_docs = loader.load()
    
    # SAFETY CHECK: Print the metadata of the first document to verify 'source' exists
    if raw_docs:
        print(f"Sample Metadata Check: {raw_docs[0].metadata}")
    
    print(f"Success: Found {len(raw_docs)} FAQ pages.")

    # 2. Chunking
    # We use a slightly smaller chunk for more precise source matching
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    chunks = text_splitter.split_documents(raw_docs)
    print(f"Step 2: Created {len(chunks)} searchable pieces.")

    # 3. Embedding and Saving
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Create the FAISS index
    vector_store = FAISS.from_documents(chunks, embeddings)
    
    # Ensure the directory exists
    os.makedirs("app/data/faiss_index", exist_ok=True)
    
    # Save the database
    vector_store.save_local("app/data/faiss_index")
    print("\n[DONE] Your FAQ database is built with metadata and ready!")

if __name__ == "__main__":
    build_faq_knowledge_base()