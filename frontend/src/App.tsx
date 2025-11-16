import React, { useState } from 'react';
import Sidebar from './components/Sidebar';
import ChatArea from './components/ChatArea';
import './styles/chat.css';

export default function App(){
  const [activeChat, setActiveChat] = useState<number| null>(null);
  return (
    <div style={{display:'flex', height:'100vh', width:'100vw', background:'#0d0f14'}}>
      <Sidebar onSelectChat={(id:number)=>setActiveChat(id)} />
      {activeChat ? <ChatArea chatId={activeChat} /> : <div style={{flex:1, display:'flex', alignItems:'center', justifyContent:'center', color:'#94a3b8'}}>Select or create a chat to begin</div>}
    </div>
  );
}
