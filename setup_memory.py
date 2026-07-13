import sqlite3
import os

os.makedirs("backend/memory", exist_ok=True)

conn = sqlite3.connect("backend/memory/jarvis.db")
c = conn.cursor()

# SESSION LOG
c.execute("""
CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT,
    content TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# SMART MEMORY
c.execute("""
CREATE TABLE IF NOT EXISTS facts (
    key TEXT PRIMARY KEY,
    value TEXT
)
""")

conn.commit()
conn.close()

print("✅ ULTRA MEMORY DB CREATED")
