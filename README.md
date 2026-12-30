# DocuMind

**Live demo:** (https://documind-pc2jfpnjbs4gyoekrh4ns4.streamlit.app/)

A RAG assistant that answers IT support questions from documents and shows the file and page.

## Features
- Semantic search with Gemini embeddings and ChromaDB
- Answers with source citations
- Says "I don't know" when the documents have no answer
- Basic keyword guardrail

## Run it
1. pip install -r requirements.txt
2. Add GOOGLE_API_KEY to a .env file
3. streamlit run app.py

## Limitations
All documents are made up. The guardrail is basic and can be bypassed.

## Test results
- 20/20 passed on a small test set (`python evaluate.py`)
- 14 answerable, 4 unanswerable and 2 trick questions
- About 3 seconds per answer, measured on a local PC
- Limits: made-up documents (5 PDFs, 10 pages) and keyword-based checks