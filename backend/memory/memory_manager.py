import json
import sqlite3
import os
from datetime import datetime


class MemoryManager:

    def __init__(self):

        # ---------------- JSON ----------------
        self.json_path = "backend/memory/memory_store.json"

        if not os.path.exists(self.json_path):
            with open(self.json_path, "w") as f:
                json.dump({"facts": [], "events": []}, f)

        # ---------------- SQLITE ----------------
        self.db_path = "backend/memory/jarvis.db"
        self.conn = sqlite3.connect(self.db_path)
        self.cursor = self.conn.cursor()

        self._init_db()

    # ---------------- SQLITE INIT ----------------
    def _init_db(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS facts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT,
            value TEXT,
            timestamp TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT,
            context TEXT,
            timestamp TEXT
        )
        """)

        self.conn.commit()

    # ---------------- JSON LOAD ----------------
    def _load_json(self):

        with open(self.json_path, "r") as f:
            return json.load(f)

    # ---------------- JSON SAVE ----------------
    def _save_json(self, data):

        with open(self.json_path, "w") as f:
            json.dump(data, f, indent=4)

    # ---------------- SET FACT ----------------
    def set_fact(self, key, value):

        timestamp = str(datetime.now())

        # JSON
        data = self._load_json()
        data["facts"].append({
            "key": key,
            "value": value,
            "timestamp": timestamp
        })
        self._save_json(data)

        # SQLITE
        self.cursor.execute(
            "INSERT INTO facts (key, value, timestamp) VALUES (?, ?, ?)",
            (key, str(value), timestamp)
        )
        self.conn.commit()

    # ---------------- GET FACT ----------------
    def get_fact(self, key):

        # SQLITE PRIORITY (plus fiable)
        self.cursor.execute(
            "SELECT value FROM facts WHERE key=? ORDER BY id DESC LIMIT 1",
            (key,)
        )

        result = self.cursor.fetchone()

        if result:
            return result[0]

        return None

    # ---------------- ADD EVENT ----------------
    def add_event(self, event, context=""):

        timestamp = str(datetime.now())

        # JSON
        data = self._load_json()
        data["events"].append({
            "event": event,
            "context": context,
            "timestamp": timestamp
        })
        self._save_json(data)

        # SQLITE
        self.cursor.execute(
            "INSERT INTO events (event, context, timestamp) VALUES (?, ?, ?)",
            (event, context, timestamp)
        )
        self.conn.commit()

    # ---------------- GET HISTORY ----------------
    def get_recent_events(self, limit=10):

        self.cursor.execute(
            "SELECT event, context, timestamp FROM events ORDER BY id DESC LIMIT ?",
            (limit,)
        )

        return self.cursor.fetchall()