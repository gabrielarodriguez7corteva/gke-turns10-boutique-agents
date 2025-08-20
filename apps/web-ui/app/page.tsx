
'use client';
import React, { useState } from 'react';

export default function Page(){
  const [city, setCity] = useState('');
  const [q, setQ] = useState('minimalist sunglasses under $200');
  const [out, setOut] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  const submit = async (e: any)=>{
    e.preventDefault();
    setLoading(true);
    const base = process.env.NEXT_PUBLIC_ORCH_URL || 'http://localhost:8081';
    const r = await fetch(`${base}/chat`, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({query: q})});
    const data = await r.json();
    setOut(data);
    setLoading(false);
  };

  return (
    <main style={{maxWidth:820, margin:'40px auto', padding:24}}>
      <h1>Boutique Agents</h1>
      <p>Gemini + ADK orchestrator for Online Boutique</p>
      <form onSubmit={submit}>
        <input value={q} onChange={e=>setQ(e.target.value)} style={{width:'100%', padding:8}} />
        <button disabled={loading} style={{marginTop:12}}>{loading? 'Thinking…' : 'Ask'}</button>
      </form>
      {out && (
        <pre style={{whiteSpace:'pre-wrap', marginTop:16}}>{JSON.stringify(out, null, 2)}</pre>
      )}
    </main>
  );
}
