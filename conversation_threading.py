# conversation_threading.py
# Simple sessions save/load for conversations

import os
import json
import uuid
from typing import Dict, Any, List

SESS_ROOT = os.path.join(os.getcwd(), "sessions")
os.makedirs(SESS_ROOT, exist_ok=True)

def new_session(user_id: str, title: str="") -> Dict[str,Any]:
    sid = str(uuid.uuid4())
    s = {"id": sid, "user": user_id, "title": title, "messages": [], "created_at": __import__("datetime").datetime.now().isoformat()}
    with open(os.path.join(SESS_ROOT, f"{sid}.json"), "w", encoding="utf-8") as f:
        json.dump(s, f, indent=2, ensure_ascii=False)
    return s

def append_message(session_id: str, role: str, text: str):
    path = os.path.join(SESS_ROOT, f"{session_id}.json")
    if not os.path.exists(path):
        raise FileNotFoundError("Session not found")
    with open(path, "r", encoding="utf-8") as f:
        s = json.load(f)
    s["messages"].append({"role": role, "text": text, "ts": __import__("datetime").datetime.now().isoformat()})
    with open(path, "w", encoding="utf-8") as f:
        json.dump(s, f, indent=2, ensure_ascii=False)
    return s

def load_session(session_id: str) -> Dict[str,Any]:
    path = os.path.join(SESS_ROOT, f"{session_id}.json")
    if not os.path.exists(path):
        raise FileNotFoundError("Session not found")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def list_sessions(user_id: str) -> List[Dict[str,Any]]:
    out = []
    for fname in os.listdir(SESS_ROOT):
        if fname.endswith(".json"):
            with open(os.path.join(SESS_ROOT, fname), "r", encoding="utf-8") as f:
                s = json.load(f)
                if s.get("user") == user_id:
                    out.append({"id": s["id"], "title": s.get("title",""), "messages_count": len(s.get("messages", []))})
    return out
