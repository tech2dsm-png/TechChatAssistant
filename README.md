===========================================================
                   SANKALANAI: TECH CHAT ASSISTANT
===========================================================

I built this project to help search through messy technical 
documents and FAQs. 

It's a RAG (Retrieval-Augmented Generation) system that lets 
you interact with your local HTML files to get answers quickly 
without scrolling through pages of code.

===========================================================
THE PROBLEM I SOLVED
-----------------------------------------------------------
Technical FAQs are often stored in poorly structured HTML files. 
Standard keyword search usually fails if the user doesn't use 
the exact right word. 

This project understands the "intent" of the question and finds 
the correct answer even if the phrasing is different.

===========================================================
PERFORMANCE RESULTS (CURRENT BASELINE)
-----------------------------------------------------------
• Search Accuracy : 70% (The system found the right info 2 out of 3 times)
• Response Speed  : 0.39 seconds (Almost instant)
• Data Size      : 893 small chunks created from about 400 FAQs

Note: The 66% score is because some source HTML files are messy. 
Sometimes a question and its answer get split into two chunks. 
This will be fixed in the next update.

===========================================================
HOW THE DATA FLOWS
-----------------------------------------------------------
1. INGESTION   : Reads all .html files in the Docs/FAQ folder.
2. CLEANING    : Strips out extra code and breaks text into chunks.
3. VECTORIZING : Uses FAISS to convert text chunks into embeddings for semantic search.
4. RETRIEVAL   : Finds the most relevant chunk and sends it to Llama 3.2 to summarize the answer.

===========================================================
TOOLS I USED
-----------------------------------------------------------
• Python        : Core logic
• FastAPI       : Fast, responsive chat
• FAISS         : Smart semantic search
• Ollama        : Run AI model locally (keeps data private)
• BeautifulSoup : Extract text from messy HTML files

===========================================================
SETUP INSTRUCTIONS
-----------------------------------------------------------
1. Install libraries:
      pip install -r requirements.txt

2. Load your data:
      Drop HTML files into Docs/FAQ
      python ingest.py

3. Check stats:
      python scripts/evaluate.py

4. Start Chatting:
      uvicorn app.main:app --reload

===========================================================
WHAT I’M FIXING NEXT
-----------------------------------------------------------
• Better Data Cleaning : Convert messy HTML into clean Markdown 
  text to remove confusing tags.

• Smart Splitting      : Split text by "Question" and "Answer" 
  pairs instead of character count to preserve context.

• Hybrid Search        : Combine Meaning Search with Keyword 
  Search to catch technical terms like "PL/SQL" more reliably.

===========================================================
