/* FINAL WORKING API FOR JARRY */

export const BACKEND_URL = "http://localhost:8000";
export const WS_URL = "ws://localhost:8000/ws/chat";

export interface Message {
  role: "user" | "jarry";
  text: string;
  timestamp?: string;
}

export interface Chat {
  id: number;
  title: string;
}

class WSClient {
  ws: WebSocket | null = null;
  onMessage: ((msg: Message) => void) | null = null;
  onStatus: ((connected: boolean) => void) | null = null;

  constructor() {
    this.connect();
  }

  connect() {
    this.ws = new WebSocket(WS_URL);

    this.ws.onopen = () => {
      console.log("WS CONNECTED");
      this.onStatus?.(true);
    };

    this.ws.onmessage = (e) => {
      const data = JSON.parse(e.data);
      if (data.type === "message") {
        this.onMessage?.({
          role: data.role,
          text: data.text,
          timestamp: new Date().toISOString(),
        });
      }
    };

    this.ws.onclose = () => {
      console.log("WS DISCONNECTED");
      this.onStatus?.(false);
      setTimeout(() => this.connect(), 1000);
    };
  }

  send(chat_id: number, text: string) {
    this.ws?.send(
      JSON.stringify({
        type: "send",
        chat_id,
        message: text,
      })
    );
  }
}

export const wsClient = new WSClient();

/* REST HELPERS */
export async function createChat(title = "New Chat") {
  const res = await fetch(`${BACKEND_URL}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title }),
  });

  return res.json();
}

export async function listChats() {
  const res = await fetch(`${BACKEND_URL}/api/chats`);
  return res.json();
}

export async function getMessages(chat_id: number) {
  const res = await fetch(`${BACKEND_URL}/api/chats/${chat_id}/messages`);
  return res.json();
}

export async function sendREST(chat_id: number, text: string) {
  const res = await fetch(`${BACKEND_URL}/api/chat/${chat_id}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message: text }),
  });

  return res.json();
}
