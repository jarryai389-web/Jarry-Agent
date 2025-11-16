import React, { useEffect, useState } from 'react';
import { listMemory, saveMemory, updateMemory, deleteMemory, MemoryEntry } from '../api';

export default function SidebarMemory() {
  const [items, setItems] = useState<MemoryEntry[]>([]);
  const [category, setCategory] = useState('general');
  const [key, setKey] = useState('');
  const [value, setValue] = useState('');
  const [editingId, setEditingId] = useState<number| null>(null);

  async function refresh() {
    const m = await listMemory();
    setItems(m);
  }

  useEffect(()=>{ refresh() }, []);

  async function handleSave() {
    if (!key.trim()) return alert('Key required');
    if (editingId) {
      await updateMemory(editingId, {category, key, value});
      setEditingId(null);
    } else {
      await saveMemory({category, key, value});
    }
    setKey(''); setValue('');
    refresh();
  }

  async function handleEdit(it: MemoryEntry) {
    setEditingId(it.id || null);
    setCategory(it.category);
    setKey(it.key);
    setValue(it.value);
  }

  async function handleDelete(id?: number) {
    if(!id) return;
    await deleteMemory(id);
    refresh();
  }

  return (
    <div style={{padding: 16, width: 320, borderLeft: '1px solid rgba(255,255,255,0.06)', background: 'linear-gradient(180deg,#0c0e12,#0b0d11)'}}>
      <h3 style={{color:'#fff'}}>JARRY Memory</h3>
      <div style={{display:'grid', gap:8}}>
        <input placeholder="category" value={category} onChange={e=>setCategory(e.target.value)} />
        <input placeholder="key (short title)" value={key} onChange={e=>setKey(e.target.value)} />
        <textarea placeholder="value" value={value} onChange={e=>setValue(e.target.value)} />
        <div style={{display:'flex', gap:8}}>
          <button onClick={handleSave}>Save</button>
          {editingId && <button onClick={()=>{ setEditingId(null); setKey(''); setValue('');}}>Cancel</button>}
        </div>
      </div>

      <hr style={{margin:'12px 0', borderColor:'rgba(255,255,255,0.06)'}}/>

      <div style={{maxHeight: 360, overflowY:'auto', display:'flex',flexDirection:'column',gap:8}}>
        {items.map(it => (
          <div key={it.id} style={{padding:10, borderRadius:8, background:'rgba(255,255,255,0.02)'}}>
            <div style={{display:'flex', justifyContent:'space-between', alignItems:'center'}}>
              <strong style={{color:'#fff'}}>{it.key}</strong>
              <div>
                <button onClick={()=>handleEdit(it)} style={{marginRight:8}}>Edit</button>
                <button onClick={()=>handleDelete(it.id)}>Delete</button>
              </div>
            </div>
            <div style={{color:'#cbd5e1', fontSize:13}}>{it.category} — {it.value}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
