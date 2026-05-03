import React, { useEffect, useState } from "react";
import axios from "axios";
import { openDB } from 'idb';

const API = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api";

export default function App(){
  const [token, setToken] = useState<string | null>(null);
  const [substations, setSubstations] = useState<any[]>([]);
  const [selectedSub, setSelectedSub] = useState<number| null>(null);

  useEffect(()=>{
    // init IndexedDB
    (async ()=>{
      const db = await openDB('inspections-db', 1, {
        upgrade(db){
          db.createObjectStore('inspections', { keyPath: 'id', autoIncrement: true });
          db.createObjectStore('sync_queue', { keyPath: 'id', autoIncrement: true });
        }
      });
      console.log('IDB ready', db);
    })();
  },[]);

  const loginDemo = async (username:string, password:string) => {
    try{
      const res = await axios.post(`${API}/auth/login`, { username, password });
      setToken(res.data.access_token);
      axios.defaults.headers.common['Authorization'] = `Bearer ${res.data.access_token}`;
      alert("Login OK");
      const subs = await axios.get(`${API}/equipment/substations`);
      setSubstations(subs.data);
    }catch(e:any){
      alert("Login failed");
    }
  }

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold">Inspections PWA (Demo)</h1>
      {!token ? (
        <div className="mt-4">
          <button onClick={()=>loginDemo('user','userpass')} className="btn">Login user</button>
          <button onClick={()=>loginDemo('admin','adminpass')} className="btn ml-2">Login admin</button>
          <button onClick={()=>loginDemo('master','masterpass')} className="btn ml-2">Login master</button>
        </div>
      ) : (
        <>
          <div className="mt-4">
            <label>Subestación: </label>
            <select onChange={(e)=>setSelectedSub(Number(e.target.value))} value={selectedSub ?? ''}>
              <option value=''>Selecciona</option>
              {substations.map(s=>(<option key={s.id} value={s.id}>{s.name}</option>))}
            </select>
          </div>
          <div className="mt-4">
            <h2>Nuevo</h2>
            <button className="btn" onClick={()=>alert('Aquí abre selector de formulario')}>Nueva Inspección</button>
            <button className="btn ml-2" onClick={()=>alert('Ver histórico')}>Histórico</button>
          </div>
        </>
      )}
    </div>
  );
}
