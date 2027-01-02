import pymupdf
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

def build_store(name, data, embeddings):
    pdf = pymupdf.open(stream=data, filetype="pdf")
    if pdf.page_count > 20:
        raise ValueError("Please upload 20 pages or fewer.")

    pages = [Document(page_content=p.get_text(),
                      metadata={"source": name, "page": n})
             for n, p in enumerate(pdf, start=1)]
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(pages)
    if not chunks:
        raise ValueError("No readable text. Scanned PDFs are not supported.")

    store = InMemoryVectorStore(embeddings)
    store.add_documents(chunks)
    return store