const BASE = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
export type Passenger = { Pclass:number; Sex:string; Age?:number|null; SibSp:number; Parch:number; Fare?:number|null; Embarked?:string|null; };
export async function predict(p: Passenger){
  const r = await fetch(`${BASE}/predict`, { method:"POST", headers:{ "Content-Type":"application/json" }, body: JSON.stringify(p) });
  if(!r.ok) throw new Error(await r.text());
  return r.json() as Promise<{survival_probability:number; survived:boolean}>;
}
