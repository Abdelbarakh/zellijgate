import sqlite3
from contextlib import closing
from dataclasses import astuple
from pathlib import Path
from .models import AuditEvent


class AuditRepository:
    def __init__(self, path: Path):
        self.path = path
        with closing(sqlite3.connect(path)) as db:
            db.execute("""CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY, request_id TEXT, timestamp TEXT, tool TEXT,
                decision TEXT, reason TEXT, status TEXT, flagged INTEGER, latency_ms REAL
            )""")

    def append(self, event: AuditEvent) -> None:
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO events VALUES(NULL,?,?,?,?,?,?,?,?)", astuple(event))
            db.execute("DELETE FROM events WHERE id <= (SELECT MAX(id) FROM events) - ?", (1000,))

    def recent(self) -> list[AuditEvent]:
        with closing(sqlite3.connect(self.path)) as db:
            rows = db.execute("SELECT * FROM events ORDER BY id DESC LIMIT ?", (100,))
            return [AuditEvent(*row[1:]) for row in rows]
