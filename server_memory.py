# new helper module to manage sqlite DB for chats + memories
import sqlite3
import threading
import os
from typing import List, Dict, Any

DB_PATH = os.path.join(os.path.dirname(__file__), "jarry_memory.db")
_lock = threading.Lock()

def _get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        # chats table: stores chat sessions
        cur.execute("""CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            last_updated TEXT DEFAULT (datetime('now'))
        )""")
        # messages: belongs to chat id
        cur.execute("""CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id INTEGER,
            role TEXT, -- 'user' or 'jarry'
            text TEXT,
            timestamp TEXT DEFAULT (datetime('now')),
            FOREIGN KEY(chat_id) REFERENCES chats(id) ON DELETE CASCADE
        )""")
        # memory entries
        cur.execute("""CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            key TEXT,
            value TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            updated_at TEXT DEFAULT (datetime('now'))
        )""")
        conn.commit()
        conn.close()

def create_chat(title: str = "New Chat") -> int:
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO chats (title) VALUES (?)", (title,))
        cid = cur.lastrowid
        conn.commit()
        conn.close()
        return cid

def list_chats() -> List[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, title, created_at, last_updated FROM chats ORDER BY last_updated DESC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def get_messages(chat_id: int) -> List[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, role, text, timestamp FROM messages WHERE chat_id=? ORDER BY id", (chat_id,))
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def add_message(chat_id: int, role: str, text: str):
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO messages (chat_id, role, text) VALUES (?, ?, ?)", (chat_id, role, text))
        cur.execute("UPDATE chats SET last_updated = datetime('now') WHERE id = ?", (chat_id,))
        conn.commit()
        conn.close()

def delete_chat(chat_id: int):
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("DELETE FROM chats WHERE id = ?", (chat_id,))
        conn.commit()
        conn.close()

def save_memory(category: str, key: str, value: str) -> int:
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO memory (category, key, value) VALUES (?, ?, ?)", (category, key, value))
        mid = cur.lastrowid
        conn.commit()
        conn.close()
        return mid

def list_memory() -> List[Dict[str, Any]]:
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, category, key, value, created_at, updated_at FROM memory ORDER BY id DESC")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows

def update_memory(mid: int, category: str, key: str, value: str):
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("UPDATE memory SET category=?, key=?, value=?, updated_at = datetime('now') WHERE id=?", (category, key, value, mid))
        conn.commit()
        conn.close()

def delete_memory(mid: int):
    with _lock:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute("DELETE FROM memory WHERE id=?", (mid,))
        conn.commit()
        conn.close()

# initialize DB immediately
init_db()
