/* Frontend API client for REST + WebSocket with memory + chats support */
export const BACKEND_URL = (window as any).__BACKEND_URL__ || "http://localhost:8000";
export const WS_URL = (window as any).__WS_URL__ || "ws://localhost:8000/ws/chat";

export type Chat = {
  id: number;
  title: string;
  created_at: string;
  last_updated: string;
};

export type Message = {
  id?: number;
  chat_id?: number;
  role: "user" | "jarry";
  text: string;
  timestamp?: string;
};

export type MemoryEntry = {
  id?: number;
  category: string;
  key: string;
  value: string;
  created_at?: string;
  updated_at?: string;
};

export async function createChat(title: string = "New Chat") {
  const res = await fetch(`${BACKEND_URL}/api/chat`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({title})
  });
  return res.json();
}

export async function listChats(): Promise<Chat[]> {
  const res = await fetch(`${BACKEND_URL}/api/chats`);
  return res.json();
}

export async function getMessages(chat_id: number): Promise<Message[]> {
  const res = await fetch(`${BACKEND_URL}/api/chats/${chat_id}/messages`);
  return res.json();
}

export async function sendMessageREST(chat_id: number, message: string) {
  const res = await fetch(`${BACKEND_URL}/api/chat/${chat_id}`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({message})
  });
  return res.json();
}

// Memory endpoints
export async function listMemory(): Promise<MemoryEntry[]> {
  const res = await fetch(`${BACKEND_URL}/api/memory`);
  return res.json();
}
export async function saveMemory(entry: {category:string,key:string,value:string}) {
  const res = await fetch(`${BACKEND_URL}/api/memory`, {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify(entry)
  });
  return res.json();
}
export async function updateMemory(id:number, entry:{category:string,key:string,value:string}) {
  const res = await fetch(`${BACKEND_URL}/api/memory/${id}`, {
    method:"PUT",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify(entry)
  });
  return res.json();
}
export async function deleteMemory(id:number) {
  const res = await fetch(`${BACKEND_URL}/api/memory/${id}`, { method:"DELETE" });
  return res.json();
}

/* WebSocket manager with reconnect + queue */
type OnMessageFn = (msg:any)=>void;
type OnStatusFn = (connected:boolean)=>void;

class WSClient {
  ws: WebSocket | null = null;
  url: string;
  onMessage: OnMessageFn | null = null;
  onStatus: OnStatusFn | null = null;
  queue: any[] = [];
  connected = false;
  reconnectDelay = 2000;
  reconnectTimer: any = null;

  constructor(url:string) {
    this.url = url;
    this.connect();
  }

  connect() {
    try {
      this.ws = new WebSocket(this.url);
      this.ws.onopen = () => {
        this.connected = true;
        if (this.onStatus) this.onStatus(true);
        // flush queue
        while(this.queue.length>0) {
          const msg = this.queue.shift();
          this.ws!.send(JSON.stringify(msg));
        }
      };
      this.ws.onmessage = (ev) => {
        try {
          const data = JSON.parse(ev.data);
          if (this.onMessage) this.onMessage(data);
        } catch(e) { console.error('ws parse err', e); }
      };
      this.ws.onclose = () => {
        this.connected = false;
        if (this.onStatus) this.onStatus(false);
        this.scheduleReconnect();
      };
      this.ws.onerror = () => {
        this.connected = false;
        if (this.onStatus) this.onStatus(false);
        this.scheduleReconnect();
      };
    } catch (e) {
      this.scheduleReconnect();
    }
  }

  scheduleReconnect() {
    if (this.reconnectTimer) return;
    this.reconnectTimer = setTimeout(()=>{
      this.reconnectTimer = null;
      this.connect();
    }, this.reconnectDelay);
  }

  send(msg:any) {
    if (!this.ws || this.ws.readyState !== WebSocket.OPEN) {
      this.queue.push(msg);
      return;
    }
    this.ws.send(JSON.stringify(msg));
  }

  close(){
    if (this.ws) { this.ws.close(); this.ws = null; }
  }
}

export const wsClient = new WSClient(WS_URL);
