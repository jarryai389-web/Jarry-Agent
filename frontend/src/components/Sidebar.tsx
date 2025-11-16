import React, { useState } from 'react';
import SidebarChats from './SidebarChats';
import MemoryPanel from './MemoryPanel';

export default function Sidebar({ onSelectChat }:{onSelectChat:(id:number)=>void}) {
  const [view, setView] = useState<'chats'|'memory'>('chats');
  return (
    <div style={{display:'flex', flexDirection:'column', height:'100vh', width:320}}>
      <div style={{display:'flex', padding:12, gap:8, alignItems:'center', justifyContent:'space-between'}}>
        <h2 style={{color:'#fff'}}>JARRY</h2>
        <div>
          <button onClick={()=>setView('chats')}>Chats</button>
          <button onClick={()=>setView('memory')}>Memory</button>
        </div>
      </div>
      <div style={{flex:1, overflow:'auto'}}>
        {view==='chats' ? <SidebarChats onSelectChat={onSelectChat}/> : <MemoryPanel/>}
      </div>
    </div>
  );
}
