import os
import sys
import time
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# -------------------------------
# 1. Ensure project root is in sys.path
# -------------------------------
project_root = os.path.dirname(os.path.abspath(__file__))  # scripts/
sys.path.append(project_root)
sys.path.append(os.path.join(project_root, ".."))  # Project root

# -------------------------------
# 2. Correct import for your agent
# -------------------------------
from app.engine.agent import run_sankalan_agent  # Correct path

# -------------------------------
# 3. FAISS index path & embeddings (optional, for keyword comparison)
# -------------------------------
faiss_path = os.path.join(project_root, "..", "app", "data", "faiss_index")
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

# -------------------------------
# 4. Load FAISS index once for keyword search
# -------------------------------
if not os.path.exists(faiss_path):
    print(f"Error: FAISS index not found at {faiss_path}. Run ingest.py first.")
    sys.exit(1)

vector_db = FAISS.load_local(faiss_path, embeddings, allow_dangerous_deserialization=True)

# -------------------------------
# 5. Count total documents/chunks
# -------------------------------
all_docs = vector_db.docstore._dict
num_chunks = len(all_docs)
print(f"Total searchable chunks in FAISS: {num_chunks}")

# -------------------------------
# 6. Test queries
# -------------------------------
test_queries = [
    {"question": "What is SQL?", "answer": "Structured Query Language"},
    {"question": "What is Join in SQL.?", "answer": "Join operation combines tables"},
    {"question": "What is Primary Key in SQL?", "answer": "A primary key in a Database is uniquely identifying each record or row within a table. It is a special attribute that ensures data integrity and facilitates efficient data management and retrieval."},
]

# -------------------------------
# 7. Run agent evaluation
# -------------------------------
correct = 0
response_times = []

for query in test_queries:
    start = time.time()
    response = run_sankalan_agent(query["question"])
    end = time.time()

    response_times.append(end - start)

    if query["answer"].lower() in response.lower():
        correct += 1

retrieval_accuracy = round((correct / len(test_queries)) * 100, 2)
avg_response_time = round(sum(response_times) / len(response_times), 2)

# -------------------------------
# 8. Keyword search comparison
# -------------------------------
keyword_correct = 0
for query in test_queries:
    results = vector_db.similarity_search(query["question"], k=5)
    combined_text = " ".join([doc.page_content for doc in results])
    if query["answer"].lower() in combined_text.lower():
        keyword_correct += 1

keyword_accuracy = round((keyword_correct / len(test_queries)) * 100, 2)

# -------------------------------
# 9. Print results
# -------------------------------
print("\n===== PERFORMANCE & EVALUATION =====")
print(f"Indexed HTML documents (chunks): {num_chunks}")
print(f"Test Queries Evaluated: {len(test_queries)}")
print(f"Retrieval Accuracy (Agent using FAISS + LLM): {retrieval_accuracy}%")
print(f"Keyword Search Accuracy: {keyword_accuracy}%")
print(f"Average Response Time: {avg_response_time} seconds")
print("====================================\n")
