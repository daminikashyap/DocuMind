from pathlib import Path
import pymupdf
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
load_dotenv()
from langchain_chroma import Chroma

# 1. Read every page
pages = []
for path in Path("data").glob("*.pdf"):
    for number, page in enumerate(pymupdf.open(path), start=1):
        info = {"source": path.name, "page": number}
        pages.append(Document(page_content=page.get_text(), metadata=info))

# 2. Split into small pieces
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(pages)

# 3. Turn into numbers and store
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
db = Chroma(collection_name="documind", embedding_function=embeddings, persist_directory="chroma_db")
ids = [f"chunk-{i}" for i in range(len(chunks))]
db.add_documents(chunks, ids=ids)
print("Pages:", len(pages), "Chunks:", len(chunks))

# 4. Test the search
for result in db.similarity_search("My request is stuck in pending", k=2):
    print(result.metadata["source"], "page", result.metadata["page"])