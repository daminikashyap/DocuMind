import time
from pathlib import Path
import pymupdf
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# 1. Read every page
pages = []
for path in sorted(Path("data").glob("*.pdf")):
    for number, page in enumerate(pymupdf.open(path), start=1):
        info = {"source": path.name, "page": number}
        pages.append(Document(page_content=page.get_text(), metadata=info))

# 2. Split into small pieces
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = splitter.split_documents(pages)
print("Pages:", len(pages), "Chunks:", len(chunks))

# 3. Store only if the count does not match
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
db = Chroma(collection_name="documind", embedding_function=embeddings, persist_directory="chroma_db")

if len(db.get()["ids"]) != len(chunks):
    db.reset_collection()
    for start in range(0, len(chunks), 20):
        db.add_documents(chunks[start:start + 20])
        print("Stored", min(start + 20, len(chunks)), "of", len(chunks))
        time.sleep(15)
else:
    print("Already stored. Nothing to do.")