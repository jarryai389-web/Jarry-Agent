# vector_memory.py
# Provides embeddings-based semantic memory with fallback to TF-IDF.
# Optional fast libs: sentence-transformers, faiss-cpu
# Fallback: sklearn TfidfVectorizer + cosine similarity.

import os
import json
import threading
from typing import List, Dict, Any, Optional
from pathlib import Path

STORE_DIR = os.path.join(os.getcwd(), "vector_memory")
os.makedirs(STORE_DIR, exist_ok=True)
INDEX_FILE = os.path.join(STORE_DIR, "index.json")

_lock = threading.Lock()

def _load_index() -> Dict[str, Any]:
    if not os.path.exists(INDEX_FILE):
        return {"items": []}
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _save_index(idx: Dict[str, Any]):
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(idx, f, indent=2, ensure_ascii=False)

# Try optional heavy libs
_HAS_ST = False
_HAS_FAISS = False
try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    _HAS_ST = True
    model = SentenceTransformer("all-MiniLM-L6-v2")
except Exception:
    model = None

try:
    import faiss
    _HAS_FAISS = True
except Exception:
    pass

# Fallback TF-IDF
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    _HAS_SKLEARN = True
    _tfidf_vect = None
except Exception:
    _HAS_SKLEARN = False

def add_item(text: str, meta: Dict[str,Any]=None) -> dict:
    with _lock:
        idx = _load_index()
        item = {"id": str(len(idx["items"])+1), "text": text, "meta": meta or {}}
        if _HAS_ST:
            emb = model.encode([text]).tolist()[0]
            item["embedding"] = emb
        else:
            item["embedding"] = None
        idx["items"].append(item)
        _save_index(idx)
    return item

def _compute_embedding(text: str):
    if _HAS_ST:
        return model.encode([text])[0]
    return None

def _search_tfidf(query: str, top_k: int=5):
    idx = _load_index()
    texts = [it["text"] for it in idx["items"]]
    if not texts:
        return []
    global _tfidf_vect
    if _tfidf_vect is None:
        _tfidf_vect = TfidfVectorizer().fit(texts + [query])
    vects = _tfidf_vect.transform(texts)
    qv = _tfidf_vect.transform([query])
    sims = cosine_similarity(qv, vects)[0]
    pairs = sorted(enumerate(sims), key=lambda x: -x[1])[:top_k]
    return [{"score": float(s), "item": idx["items"][i]} for i,s in pairs]

def query(query_text: str, top_k: int=5) -> List[Dict[str,Any]]:
    idx = _load_index()
    if _HAS_ST and any(it.get("embedding") for it in idx["items"]):
        q_emb = _compute_embedding(query_text)
        # brute-force nearest via numpy
        import numpy as np
        embs = [it["embedding"] for it in idx["items"]]
        if not any(embs):
            return _search_tfidf(query_text, top_k)
        arr = np.array(embs)
        qv = np.array(q_emb)
        sims = (arr @ qv) / (np.linalg.norm(arr, axis=1) * (np.linalg.norm(qv)+1e-9))
        pairs = sorted(list(enumerate(sims)), key=lambda x:-x[1])[:top_k]
        return [{"score": float(s), "item": idx["items"][i]} for i,s in pairs]
    else:
        if _HAS_SKLEARN:
            return _search_tfidf(query_text, top_k)
        else:
            # simple substring fallback
            items = [it for it in idx["items"] if query_text.lower() in it["text"].lower()]
            return [{"score":1.0, "item":it} for it in items[:top_k]]
