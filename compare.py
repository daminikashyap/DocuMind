import time
from rag import db, llm
from rerank import rerank
from hybrid import hybrid_search, COMMON

# question, expected file, expected page (None = any page)
tests = [
    ("Jobs are waiting and never begin. Where do I look?", "concurrent_manager", 1),
    ("Fewer workers are running than planned. What now?", "concurrent_manager", 2),
    ("The Java app server is crawling. What do I inspect?", "weblogic", 1),
    ("What evidence should I save before a bounce?", "weblogic", 2),
    ("Which things are risky to remove when storage runs out?", "linux_disk", 2),
    ("Screens are hanging for users. What is the first check?", "database_lock", 1),
    ("Who must agree before a session is terminated?", "database_lock", 2),
    ("What paperwork follows a total outage?", "incident_policy", 2),
    ("Two transactions wait on each other forever. What happens?", "postgres_locking", None),
    ("Can an application define its own locks?", "postgres_locking", None),
    ("Why must old transaction IDs be frozen?", "postgres_vacuum", None),
    ("What cleans up dead rows automatically?", "postgres_vacuum", None),
    ("How can I back up every database in the cluster at once?", "postgres_backup", None),
    ("How do I load a saved SQL file back?", "postgres_backup", None),
]

searches = {
    "Meaning only": lambda q: db.similarity_search(q, k=3),
    "Hybrid": lambda q: hybrid_search(db, q),
}
searches["Improved hybrid"] = lambda q: hybrid_search(db, q, skip=COMMON, weight=0.3)
searches["Reranked"] = lambda q: rerank(llm, db, q)
tests += [
    ("pg_dumpall", "postgres_backup", None),
    ("du -sh", "linux_disk", 1),
    ("P2", "incident_policy", 1),
    ("autovacuum", "postgres_vacuum", None),
    ("advisory locks", "postgres_locking", None),
]
for name, search in searches.items():
    first, top3 = 0, 0
    print("\n" + name)
    for question, source, page in tests:
        hits = [source in r.metadata["source"] and page in (None, r.metadata["page"])
                for r in search(question)]
        first += hits[0]
        top3 += any(hits)
        if not hits[0]:
            print("  Not first:", question)
        time.sleep(7)
    print(f"Best result correct: {first}/{len(tests)}")
    print(f"Correct in top 3: {top3}/{len(tests)}")