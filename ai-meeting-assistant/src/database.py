"""
Database layer for AI Meeting Assistant.
Handles SQLite storage of raw notes and structured summaries.
"""

import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "../sql/meetings.db")
SCHEMA_PATH = os.path.join(os.path.dirname(__file__), "../sql/schema.sql")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    with open(SCHEMA_PATH) as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    print("Database initialized.")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def save_meeting(title: str, date: str, attendees: str, raw_notes: str) -> int:
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO meetings (title, date, attendees, raw_notes) VALUES (?,?,?,?)",
        (title, date, attendees, raw_notes)
    )
    conn.commit()
    meeting_id = cur.lastrowid
    conn.close()
    return meeting_id


def save_summary(meeting_id: int, summary: dict):
    conn = get_connection()
    conn.execute(
        """INSERT INTO meeting_summaries
           (meeting_id, summary, action_items, deadlines, blockers)
           VALUES (?,?,?,?,?)""",
        (
            meeting_id,
            summary.get("summary", ""),
            json.dumps(summary.get("action_items", [])),
            json.dumps(summary.get("deadlines", [])),
            json.dumps(summary.get("blockers", [])),
        )
    )
    conn.commit()
    conn.close()


def get_all_meetings() -> list:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM meetings ORDER BY date DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_summary(meeting_id: int) -> dict | None:
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM meeting_summaries WHERE meeting_id=? ORDER BY generated_at DESC LIMIT 1",
        (meeting_id,)
    ).fetchone()
    conn.close()
    if not row:
        return None
    result = dict(row)
    result["action_items"] = json.loads(result["action_items"] or "[]")
    result["deadlines"]    = json.loads(result["deadlines"]    or "[]")
    result["blockers"]     = json.loads(result["blockers"]     or "[]")
    return result
