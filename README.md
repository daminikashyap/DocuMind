# DocuMind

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