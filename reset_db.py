import sqlite3

DB = "backend/memory/jarvis.db"

conn = sqlite3.connect(DB)
c = conn.cursor()

# RESET EVENTS PROPRE
c.execute("DROP TABLE IF EXISTS events")

c.execute("""
CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT,
    content TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("✅ EVENTS RESET CLEAN OK")