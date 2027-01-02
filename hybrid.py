import re
from rank_bm25 import BM25Okapi
from langchain_core.documents import Document

COMMON = set("a an and are be before can do does for from how i in is it must my "
             "of on or should the them to what when where which who why".split())

def words(text, skip=()):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in skip]

def hybrid_search(db, question, k=3, skip=(), weight=1.0):
    meaning = db.similarity_search(question, k=10)

    data = db.get()
    docs = [Document(page_content=t, metadata=m)
            for t, m in zip(data["documents"], data["metadatas"])]
    bm25 = BM25Okapi([words(d.page_content, skip) for d in docs])
    s = bm25.get_scores(words(question, skip))
    order = sorted(range(len(docs)), key=lambda i: s[i], reverse=True)[:10]
    keyword = [docs[i] for i in order if s[i] > 0]

    scores, found = {}, {}
    for results, w in ((meaning, 1.0), (keyword, weight)):
        for rank, d in enumerate(results, start=1):
            scores[d.page_content] = scores.get(d.page_content, 0) + w / (60 + rank)
            found[d.page_content] = d

    best = sorted(scores, key=scores.get, reverse=True)[:k]
    return [found[text] for text in best]