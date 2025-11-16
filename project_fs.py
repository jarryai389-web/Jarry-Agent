# project_fs.py
# Simple per-user project workspace with basic file operations and simple versioning.

import os
import json
import shutil
import uuid
from typing import Optional

PROJECT_ROOT = os.path.join(os.getcwd(), "projects")

def _ensure_user_root(user_id: str):
    path = os.path.join(PROJECT_ROOT, user_id.replace("/", "_"))
    os.makedirs(path, exist_ok=True)
    return path

def create_project(user_id: str, project_name: str) -> dict:
    user_root = _ensure_user_root(user_id)
    proj_id = str(uuid.uuid4())
    proj_path = os.path.join(user_root, proj_id)
    os.makedirs(proj_path, exist_ok=True)
    meta = {"id": proj_id, "name": project_name, "created_at": __import__("datetime").datetime.now().isoformat()}
    with open(os.path.join(proj_path, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False)
    return meta

def list_projects(user_id: str):
    user_root = os.path.join(PROJECT_ROOT, user_id.replace("/", "_"))
    if not os.path.exists(user_root):
        return []
    out = []
    for proj in os.listdir(user_root):
        meta_file = os.path.join(user_root, proj, "meta.json")
        if os.path.exists(meta_file):
            with open(meta_file, "r", encoding="utf-8") as f:
                out.append(json.load(f))
    return out

def write_file(user_id: str, project_id: str, rel_path: str, content: str, create_backup: bool=True) -> dict:
    proj_root = os.path.join(PROJECT_ROOT, user_id.replace("/", "_"), project_id)
    if not os.path.exists(proj_root):
        raise FileNotFoundError("Project not found")
    target = os.path.join(proj_root, rel_path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    if create_backup and os.path.exists(target):
        backup_dir = os.path.join(proj_root, ".backups")
        os.makedirs(backup_dir, exist_ok=True)
        shutil.copy2(target, os.path.join(backup_dir, f"{os.path.basename(rel_path)}.{str(uuid.uuid4())}.bak"))
    with open(target, "w", encoding="utf-8") as f:
        f.write(content)
    return {"ok": True, "path": target}

def read_file(user_id: str, project_id: str, rel_path: str) -> str:
    target = os.path.join(PROJECT_ROOT, user_id.replace("/", "_"), project_id, rel_path)
    if not os.path.exists(target):
        raise FileNotFoundError("File not found")
    with open(target, "r", encoding="utf-8") as f:
        return f.read()

def delete_file(user_id: str, project_id: str, rel_path: str) -> bool:
    target = os.path.join(PROJECT_ROOT, user_id.replace("/", "_"), project_id, rel_path)
    if not os.path.exists(target):
        return False
    os.remove(target)
    return True
