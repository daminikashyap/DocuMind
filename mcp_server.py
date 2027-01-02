import json
import sqlite3
from mcp.server import MCPServer

mcp = MCPServer("dba-tools")

@mcp.tool()
def get_blocked_sessions() -> str:
    """Show blocked sessions and the sessions blocking them. Read-only."""
    db = sqlite3.connect("file:practice.db?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    rows = db.execute("""SELECT * FROM sessions
        WHERE blocked_by IS NOT NULL
        OR id IN (SELECT blocked_by FROM sessions)""").fetchall()
    db.close()
    return json.dumps([dict(r) for r in rows])

if __name__ == "__main__":
    mcp.run()