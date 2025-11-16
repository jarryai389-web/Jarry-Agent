# canvas_engine.py
# Backend-only "canvas" storage: JSON blocks per user/session
# Each canvas is a list of blocks {id, type, content, meta}

import os
import json
import uuid
from typing import List, Dict, Any

CANVAS_ROOT = os.path.join(os.getcwd(), "canvas")

def _ensure_root():
    os.makedirs(CANVAS_ROOT, exist_ok=True)

def _get_canvas_path(user_id: str, session_id: str) -> str:
    _ensure_root()
    safe_user = user_id.replace("/", "_")
    safe_session = session_id.replace("/", "_")
    dirp = os.path.join(CANVAS_ROOT, safe_user)
    os.makedirs(dirp, exist_ok=True)
    return os.path.join(dirp, f"{safe_session}.json")

def create_canvas(user_id: str, session_name: str, title: str = "") -> Dict[str, Any]:
    session_id = str(uuid.uuid4())
    canvas = {
        "id": session_id,
        "title": title or session_name,
        "owner": user_id,
        "blocks": [],
        "created_at": __import__("datetime").datetime.now().isoformat(),
        "meta": {}
    }
    path = _get_canvas_path(user_id, session_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(canvas, f, indent=2, ensure_ascii=False)
    return canvas

def load_canvas(user_id: str, session_id: str) -> Dict[str, Any]:
    path = _get_canvas_path(user_id, session_id)
    if not os.path.exists(path):
        raise FileNotFoundError("Canvas not found")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_canvas(user_id: str, session_id: str, canvas: Dict[str, Any]):
    path = _get_canvas_path(user_id, session_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(canvas, f, indent=2, ensure_ascii=False)

def add_block(user_id: str, session_id: str, block_type: str, content: Any, meta: Dict[str,Any]=None) -> Dict[str,Any]:
    canvas = load_canvas(user_id, session_id)
    block = {
        "id": str(uuid.uuid4()),
        "type": block_type,
        "content": content,
        "meta": meta or {},
        "created_at": __import__("datetime").datetime.now().isoformat()
    }
    canvas["blocks"].append(block)
    save_canvas(user_id, session_id, canvas)
    return block

def update_block(user_id: str, session_id: str, block_id: str, content: Any = None, meta: Dict[str,Any]=None):
    canvas = load_canvas(user_id, session_id)
    for b in canvas["blocks"]:
        if b["id"] == block_id:
            if content is not None:
                b["content"] = content
            if meta is not None:
                b["meta"].update(meta)
            save_canvas(user_id, session_id, canvas)
            return b
    raise KeyError("Block not found")

def delete_block(user_id: str, session_id: str, block_id: str) -> bool:
    canvas = load_canvas(user_id, session_id)
    orig = len(canvas["blocks"])
    canvas["blocks"] = [b for b in canvas["blocks"] if b["id"] != block_id]
    changed = len(canvas["blocks"]) != orig
    if changed:
        save_canvas(user_id, session_id, canvas)
    return changed

def list_user_canvases(user_id: str) -> List[Dict[str,Any]]:
    _ensure_root()
    dirp = os.path.join(CANVAS_ROOT, user_id.replace("/", "_"))
    if not os.path.exists(dirp):
        return []
    sessions = []
    for fname in os.listdir(dirp):
        if fname.endswith(".json"):
            path = os.path.join(dirp, fname)
            with open(path, "r", encoding="utf-8") as f:
                sessions.append(json.load(f))
    return sessions
