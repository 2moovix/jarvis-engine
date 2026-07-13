import sqlite3
import os
import datetime

DB_PATH = "backend/memory/jarvis.db"


def _init():
    os.makedirs("backend/memory", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS memory (
        key TEXT PRIMARY KEY,
        value TEXT
    )
    """)

    conn.commit()
    conn.close()


def set_memory(key: str, value: str):
    _init()

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    INSERT OR REPLACE INTO memory (key, value)
    VALUES (?, ?)
    """, (key, value))

    conn.commit()
    conn.close()


def get_memory(key: str):
    _init()

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT value FROM memory WHERE key=?", (key,))
    row = c.fetchone()

    conn.close()

    return row[0] if row else None


def get_all_memory():
    _init()

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("SELECT key, value FROM memory")

    data = c.fetchall()

    conn.close()

    return {k: v for k, v in data}

def add_event(event: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event TEXT
    )
    """)

    c.execute("INSERT INTO events (event) VALUES (?)", (event,))

    conn.commit()
    conn.close()


def get_last_events(limit=5):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    SELECT event FROM events
    ORDER BY id DESC
    LIMIT ?
    """, (limit,))

    rows = c.fetchall()

    conn.close()

    return [r[0] for r in rows]

def get_recent(limit=20):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
    SELECT role, content
    FROM events
    ORDER BY id DESC
    LIMIT ?
    """, (limit,))

    rows = c.fetchall()
    conn.close()

    return rows

def set_fact(key, value):
    import sqlite3
    conn = sqlite3.connect("backend/memory/jarvis.db")
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS facts (
        key TEXT PRIMARY KEY,
        value TEXT
    )
    """)

    c.execute("""
    INSERT OR REPLACE INTO facts (key, value)
    VALUES (?, ?)
    """, (key, value))

    conn.commit()
    conn.close()


def get_fact(key):
    import sqlite3
    conn = sqlite3.connect("backend/memory/jarvis.db")
    c = conn.cursor()

    c.execute("SELECT value FROM facts WHERE key=?", (key,))
    row = c.fetchone()

    conn.close()

    return row[0] if row else None

def set_project(name, data):
    set_fact(f"project_{name}", str(data))


def get_project(name):
    return get_fact(f"project_{name}")