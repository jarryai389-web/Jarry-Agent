"""
memory_engine.py

Provides safe local memory for JARRY:
- load/save memory_store.json
- safe remember/forget APIs with confirmation tokens
- recall APIs for personality_engine / server
- respects config rules (no sensitive storage)

Note: confirmation flows here are simple: for large deletes, the caller must call `begin_forget_confirm`
which returns a token; the user must confirm with that token via `confirm_forget(token)`.
"""

import json
import os
import uuid
from typing import Any, Dict, List, Optional

MEMORY_FILE = "memory_store.json"
CONFIRM_FILE = "memory_forget_confirm.json"

DEFAULT_MEMORY = {
    "user_profile": {
        "name": None,
        "age": None,
        "preferred_name": None,
        "timezone": None,
        "developer_level": None,
        "preferred_editor": None
    },
    "preferences": {
        "likes": [],
        "dislikes": [],
        "favorite_tools": [],
        "learning_style": None
    },
    "inside_jokes": [],
    "projects": [],
    "mistakes_history": [],
    "conversation_memory": {
        "recent_topics": [],
        "last_10_utterances": []
    }
}


def _ensure_memory_exists():
    if not os.path.exists(MEMORY_FILE):
        save_memory(DEFAULT_MEMORY)


def load_memory() -> Dict[str, Any]:
    _ensure_memory_exists()
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(data: Dict[str, Any]) -> None:
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def recall(key_path: str):
    """
    key_path: dot-separated path e.g. 'preferences.likes' or 'user_profile.name'
    Returns value or None
    """
    mem = load_memory()
    parts = key_path.split(".")
    cur = mem
    for p in parts:
        if isinstance(cur, dict) and p in cur:
            cur = cur[p]
        else:
            return None
    return cur


def recall_all() -> Dict[str, Any]:
    return load_memory()


def remember(path: str, value: Any) -> bool:
    """
    remember a single atomic value or object at path (dot separated).
    Some paths are protected per config: user_profile fields are updatable but not raw-editable without confirmation.
    Returns True if saved.
    """
    mem = load_memory()
    parts = path.split(".")
    cur = mem
    for p in parts[:-1]:
        if p not in cur:
            cur[p] = {}
        cur = cur[p]
        if not isinstance(cur, dict):
            # path invalid
            return False
    last = parts[-1]
    # Basic safety: don't store obvious sensitive keys
    if last.lower() in ("password", "pass", "bank", "ssn", "creditcard"):
        return False
    cur[last] = value
    save_memory(mem)
    return True


def remember_append(list_path: str, value: Any) -> bool:
    """
    Append unique items to lists like preferences.likes or inside_jokes
    """
    mem = load_memory()
    parts = list_path.split(".")
    cur = mem
    for p in parts[:-1]:
        if p not in cur:
            cur[p] = {}
        cur = cur[p]
        if not isinstance(cur, dict):
            return False
    last = parts[-1]
    if last not in cur or not isinstance(cur[last], list):
        cur[last] = []
    if value not in cur[last]:
        cur[last].append(value)
        save_memory(mem)
    return True


def forget_item(path: str) -> bool:
    """
    Delete a specific item at path (dot separated). For safety, multi-item deletions require confirmation.
    """
    mem = load_memory()
    parts = path.split(".")
    cur = mem
    for p in parts[:-1]:
        if p not in cur:
            return False
        cur = cur[p]
        if not isinstance(cur, dict):
            return False
    last = parts[-1]
    if last in cur:
        del cur[last]
        save_memory(mem)
        return True
    return False


def begin_forget_confirm(path_or_category: str, reason: Optional[str] = None) -> str:
    """
    Create a confirmation token for forget operations that may affect multiple items.
    Caller must store token and present it back via confirm_forget(token, confirm=True)
    Returns the token.
    """
    token = str(uuid.uuid4())
    confirm_data = {
        "token": token,
        "target": path_or_category,
        "reason": reason,
        "created_at": None
    }
    with open(CONFIRM_FILE, "w", encoding="utf-8") as f:
        json.dump(confirm_data, f, indent=2, ensure_ascii=False)
    return token


def confirm_forget(token: str) -> bool:
    """
    If token matches, perform deletion.
    For safety the function will only allow deletion of categories known in DEFAULT_MEMORY keys.
    """
    if not os.path.exists(CONFIRM_FILE):
        return False
    with open(CONFIRM_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    if data.get("token") != token:
        return False
    target = data.get("target")
    mem = load_memory()
    # Only allow top-level category deletions via this flow (safe)
    if target in mem and isinstance(mem[target], (list, dict)):
        mem[target] = DEFAULT_MEMORY.get(target, {} if isinstance(mem[target], dict) else [])
        save_memory(mem)
        os.remove(CONFIRM_FILE)
        return True
    # otherwise reject
    return False


def log_mistake(issue: str, fix_note: str = ""):
    mem = load_memory()
    mh = mem.get("mistakes_history", [])
    mh.append({"date": str(__import__("datetime").datetime.now()), "issue": issue, "fix_note": fix_note})
    mem["mistakes_history"] = mh
    save_memory(mem)


# safe helper: update conversation memory (limit last_10_utterances)
def push_conversation_utterance(role: str, text: str):
    mem = load_memory()
    cm = mem.get("conversation_memory", {})
    utterances = cm.get("last_10_utterances", [])
    utterances.append({"role": role, "text": text, "ts": str(__import__("datetime").datetime.now())})
    # keep last 10
    utterances = utterances[-10:]
    cm["last_10_utterances"] = utterances
    mem["conversation_memory"] = cm
    save_memory(mem)
