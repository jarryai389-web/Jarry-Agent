# OVERWRITE or extend your existing server with memory endpoints + chat endpoints
# If you already have a server:app file, merge these routers. This file is standalone and safe as an entrypoint.
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import asyncio
import json
from typing import List, Dict
import server_memory as mem
import os

app = FastAPI(title="JARRY Backend with Memory Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple in-memory websocket manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        async with self.lock:
            self.active_connections.append(websocket)

    async def disconnect(self, websocket: WebSocket):
        async with self.lock:
            if websocket in self.active_connections:
                self.active_connections.remove(websocket)

    async def broadcast(self, message: Dict):
        async with self.lock:
            for conn in list(self.active_connections):
                try:
                    await conn.send_json(message)
                except Exception:
                    # ignore send errors
                    pass

manager = ConnectionManager()

@app.on_event("startup")
async def startup_event():
    # ensure DB is initialized (server_memory already does)
    print("JARRY server starting...")

# -------- CHAT REST endpoints (for simple fetch/send flows) --------
@app.post('/api/chat/{chat_id}')
async def chat_send(chat_id: int, payload: Dict):
    text = payload.get('message', '')
    if not text:
        raise HTTPException(status_code=400, detail='Missing message')
    # add user message to DB
    mem.add_message(chat_id, 'user', text)
    # Here we simulate/generate AI reply - in your full system you'd call gemini_handler.get_gemini_response
    # To keep this self-contained, reply echoes back with simple personality injection placeholder.
    reply_text = f"oyee bhai 😭🔥 — {text}"  # minimal personality layering (frontend does more)
    mem.add_message(chat_id, 'jarry', reply_text)
    return JSONResponse({'reply': reply_text})

@app.post('/api/chat')
async def create_chat(payload: Dict = {}):
    title = payload.get('title', 'New Chat')
    cid = mem.create_chat(title)
    return JSONResponse({'chat_id': cid})

@app.get('/api/chats')
async def get_chats():
    return mem.list_chats()

@app.get('/api/chats/{chat_id}/messages')
async def get_chat_messages(chat_id: int):
    return mem.get_messages(chat_id)

@app.delete('/api/chats/{chat_id}')
async def delete_chat(chat_id: int):
    mem.delete_chat(chat_id)
    return JSONResponse({'status': 'ok'})

# -------- Memory endpoints --------
@app.get('/api/memory')
async def api_list_memory():
    return mem.list_memory()

@app.post('/api/memory')
async def api_save_memory(payload: Dict):
    category = payload.get('category', 'general')
    key = payload.get('key', '')
    value = payload.get('value', '')
    if not key:
        raise HTTPException(status_code=400, detail='Memory key required')
    mid = mem.save_memory(category, key, value)
    return JSONResponse({'id': mid})

@app.put('/api/memory/{mid}')
async def api_update_memory(mid: int, payload: Dict):
    category = payload.get('category', 'general')
    key = payload.get('key', '')
    value = payload.get('value', '')
    mem.update_memory(mid, category, key, value)
    return JSONResponse({'status': 'ok'})

@app.delete('/api/memory/{mid}')
async def api_delete_memory(mid: int):
    mem.delete_memory(mid)
    return JSONResponse({'status': 'ok'})

# -------- WebSocket endpoint for realtime chat (keeps using mem to persist messages) --------
@app.websocket('/ws/chat')
async def websocket_chat(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            payload = json.loads(data)
            # expect { type: 'send', chat_id: int, message: '...' }
            if payload.get('type') == 'send':
                chat_id = payload.get('chat_id')
                text = payload.get('message', '')
                if chat_id is None:
                    # create a default chat if not provided
                    chat_id = mem.create_chat('Auto Chat')
                # persist user message
                mem.add_message(chat_id, 'user', text)
                # generate reply (placeholder)
                reply_text = f"oyee bhai 😭🔥 — {text}"
                mem.add_message(chat_id, 'jarry', reply_text)
                # broadcast both messages to all active clients (or you could broadcast only to relevant)
                await manager.broadcast({'type': 'message', 'chat_id': chat_id, 'role': 'user', 'text': text})
                await asyncio.sleep(0.15)  # small delay
                await manager.broadcast({'type': 'message', 'chat_id': chat_id, 'role': 'jarry', 'text': reply_text})
            else:
                # unknown type - ignore
                pass
    except WebSocketDisconnect:
        await manager.disconnect(websocket)
    except Exception as e:
        await manager.disconnect(websocket)

# quick run if invoked directly
if __name__ == '__main__':
    uvicorn.run('server:app', host='127.0.0.1', port=8000, reload=True)
