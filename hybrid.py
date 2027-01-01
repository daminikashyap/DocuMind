import re
from rank_bm25 import BM25Okapi
from langchain_core.documents import Document

def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def hybrid_search(db, question, k=3):
    meaning = db.similarity_search(question, k=10)

    data = db.get()
    docs = [Document(page_content=t, metadata=m)
            for t, m in zip(data["documents"], data["metadatas"])]
    s = BM25Okapi([words(d.page_content) for d in docs]).get_scores(words(question))
    order = sorted(range(len(docs)), key=lambda i: s[i], reverse=True)[:10]
    keyword = [docs[i] for i in order if s[i] > 0]

    scores, found = {}, {}
    for results in (meaning, keyword):
        for rank, d in enumerate(results, start=1):
            scores[d.page_content] = scores.get(d.page_content, 0) + 1 / (60 + rank)
            found[d.page_content] = d

    best = sorted(scores, key=scores.get, reverse=True)[:k]
    return [found[text] for text in best]