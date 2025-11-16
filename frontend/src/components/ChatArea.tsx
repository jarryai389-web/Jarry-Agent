import React, { useEffect, useState, useRef } from 'react';
import { getMessages, sendMessageREST, wsClient, Message } from '../api';
import { MessageBubble } from './MessageBubble';
import ChatInput from './ChatInput';
import TypingIndicator from './TypingIndicator';

export default function ChatArea({ chatId }:{chatId:number}) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isTyping, setIsTyping] = useState(false);
  const endRef = useRef<HTMLDivElement|null>(null);

  useEffect(()=>{
    if(!chatId) return;
    (async ()=>{
      const msgs = await getMessages(chatId);
      setMessages(msgs.map((m:any)=>({...m, timestamp: m.timestamp})));
    })();
    // subscribe ws
    wsClient.onMessage = (data:any) => {
      if (data.type === 'message' && data.chat_id === chatId) {
        setMessages(prev => [...prev, { role: data.role, text: data.text } as any]);
      }
    };
  }, [chatId]);

  useEffect(()=>{ endRef.current?.scrollIntoView({behavior:'smooth'}) }, [messages, isTyping]);

  async function handleSend(text:string) {
    if(!text) return;
    // send over websocket for real-time
    wsClient.send({ type: 'send', chat_id: chatId, message: text });
    // optimistic UI
    setMessages(prev=>[...prev, {role:'user', text} as any]);
    setIsTyping(true);
    // backend will push jarry reply via ws; fallback also call REST
    setTimeout(async ()=>{
      // fallback: if no response after 2s, call REST chat endpoint to ensure persistence
      if (isTyping) {
        const res = await sendMessageREST(chatId, text);
        setMessages(prev=>[...prev, {role:'jarry', text: res.reply} as any]);
        setIsTyping(false);
      }
    }, 2000);
  }

  return (
    <div style={{flex:1, display:'flex', flexDirection:'column', padding:16}}>
      <div style={{flex:1, overflowY:'auto', paddingRight:8}}>
        {messages.map((m, i)=> <MessageBubble key={i} message={(m as any)} isUser={(m as any).role==='user'} />)}
        {isTyping && <TypingIndicator />}
        <div ref={endRef} />
      </div>

      <div style={{marginTop:12}}>
        <ChatInput onSend={handleSend} disabled={false}/>
      </div>
    </div>
  );
}
