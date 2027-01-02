import sqlite3

db = sqlite3.connect("practice.db")
db.execute("DROP TABLE IF EXISTS sessions")
db.execute("""CREATE TABLE sessions (
    id INTEGER, username TEXT, status TEXT,
    blocked_by INTEGER, wait_seconds INTEGER, query TEXT)""")

rows = [
    (101, "batch_job", "idle in transaction", None, 0,
     "UPDATE orders SET status = 'PAID'"),
    (102, "asha", "waiting", 101, 420,
     "UPDATE orders SET status = 'SHIPPED'"),
    (103, "ravi", "waiting", 101, 300,
     "DELETE FROM orders WHERE id = 7"),
    (104, "report_user", "active", None, 0,
     "SELECT count(*) FROM orders"),
]
db.executemany("INSERT INTO sessions VALUES (?, ?, ?, ?, ?, ?)", rows)
db.commit()
db.close()
print("Practice database ready:", len(rows), "sessions")