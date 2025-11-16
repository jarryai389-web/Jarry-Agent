import React, { useEffect, useState } from 'react';
import { listChats, createChat, getMessages, Chat } from '../api';

export default function SidebarChats({ onSelectChat }:{onSelectChat:(id:number)=>void}) {
  const [chats, setChats] = useState<Chat[]>([]);
  const [title, setTitle] = useState('');

  async function refresh() {
    const cs = await listChats();
    setChats(cs);
  }
  useEffect(()=>{ refresh() }, []);

  async function handleNew() {
    const res = await createChat(title || 'New Chat');
    const id = res.chat_id;
    setTitle('');
    refresh();
    onSelectChat(id);
  }

  return (
    <div style={{padding:16, width:260, background:'linear-gradient(180deg,#0b0d10,#0a0b0f)', borderRight:'1px solid rgba(255,255,255,0.06)'}}>
      <h3 style={{color:'#fff'}}>Chats</h3>
      <div style={{display:'flex', gap:8, marginBottom:12}}>
        <input placeholder="chat title" value={title} onChange={e=>setTitle(e.target.value)} style={{flex:1}} />
        <button onClick={handleNew}>New</button>
      </div>
      <div style={{display:'flex',flexDirection:'column', gap:6, maxHeight:420, overflowY:'auto'}}>
        {chats.map(c=>(
          <div key={c.id} style={{padding:10, borderRadius:8, cursor:'pointer', background:'rgba(255,255,255,0.02)'}} onClick={()=>onSelectChat(c.id)}>
            <div style={{color:'#fff', fontWeight:600}}>{c.title}</div>
            <div style={{color:'#94a3b8', fontSize:12}}>{c.last_updated}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
