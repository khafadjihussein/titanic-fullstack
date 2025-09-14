import { useState } from "react";
import { predict, Passenger } from "../lib/api";

export default function PassengerForm(){
  const [f,setF]=useState<Passenger>({Pclass:3,Sex:"male",Age:22,SibSp:1,Parch:0,Fare:7.25,Embarked:"S"});
  const [res,setRes]=useState<{survival_probability:number; survived:boolean}|null>(null);
  const [loading,setLoading]=useState(false);

  const set=<K extends keyof Passenger>(k:K,v:any)=>setF({...f,[k]:v});

  async function onSubmit(e:React.FormEvent){ e.preventDefault(); setLoading(true);
    try{ setRes(await predict(f)); } finally{ setLoading(false); }
  }

  return (<div className="card">
    <h3>Titanic Survival Predictor</h3>
    <form onSubmit={onSubmit} className="grid">
      <label>Pclass<select value={f.Pclass} onChange={e=>set("Pclass", +e.target.value)}><option>1</option><option>2</option><option>3</option></select></label>
      <label>Sex<select value={f.Sex} onChange={e=>set("Sex", e.target.value)}><option>male</option><option>female</option></select></label>
      <label>Age<input type="number" step="0.1" value={f.Age ?? ""} onChange={e=>set("Age", e.target.value===""?null:+e.target.value)}/></label>
      <label>SibSp<input type="number" value={f.SibSp} onChange={e=>set("SibSp", +e.target.value)}/></label>
      <label>Parch<input type="number" value={f.Parch} onChange={e=>set("Parch", +e.target.value)}/></label>
      <label>Fare<input type="number" step="0.01" value={f.Fare ?? ""} onChange={e=>set("Fare", e.target.value===""?null:+e.target.value)}/></label>
      <label>Embarked<select value={f.Embarked ?? ""} onChange={e=>set("Embarked", e.target.value || null)}><option value="">(unknown)</option><option value="S">S</option><option value="C">C</option><option value="Q">Q</option></select></label>
      <button disabled={loading}>{loading?"Predicting…":"Predict"}</button>
    </form>
    {res && <p>Survival probability: <b>{(res.survival_probability*100).toFixed(1)}%</b> — <b>{res.survived?"Survives":"Does not survive"}</b></p>}
  </div>);
}
