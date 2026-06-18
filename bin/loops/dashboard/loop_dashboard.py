"""
loop_dashboard.py — live dashboard for autonomous agent loops.

The agent-loop harness POSTs iter_start / iter_end / done events to a NotifyUrl.
Point that NotifyUrl at this service's /event endpoint and watch every loop in real time.

    pip install fastapi uvicorn
    python loop_dashboard.py            # serves http://localhost:8350  (dashboard + ingest)
    # agent-loop.ps1 already defaults -NotifyUrl to http://localhost:8350/event

NOTE: default port is 8350, NOT 8300 — :8300 is the JARVIS event bus (jarvis-voice/jarvis-ui).
Override with DASH_PORT. To re-emit every event to your real JARVIS bus, set FORWARD_URL, e.g.:
    FORWARD_URL=http://localhost:8300/bus python loop_dashboard.py
"""
import os, json, time, asyncio, threading, urllib.request
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse, JSONResponse

app = FastAPI()

RUNS: dict[str, dict] = {}                 # run_id -> latest state
LOG:  list[dict] = []                       # recent events (capped)
SUBSCRIBERS: set[asyncio.Queue] = set()
FORWARD_URL = os.environ.get("FORWARD_URL", "")


def _forward(payload: dict):
    if not FORWARD_URL:
        return
    def _post():
        try:
            req = urllib.request.Request(
                FORWARD_URL, data=json.dumps(payload).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            urllib.request.urlopen(req, timeout=3).read()
        except Exception:
            pass
    threading.Thread(target=_post, daemon=True).start()


def _apply(ev: dict):
    """Fold an incoming event into per-run state."""
    rid = ev.get("run_id") or ev.get("agent") or "unknown"
    r = RUNS.setdefault(rid, {
        "run_id": rid, "agent": ev.get("agent", "?"), "status": "running",
        "iter": 0, "max_iters": ev.get("max_iters", 0),
        "spent": 0.0, "max_usd": ev.get("max_usd", 0),
        "failing_history": [], "gate": [], "branch": ev.get("branch", ""),
    })
    r["agent"] = ev.get("agent", r["agent"])
    if "max_iters" in ev: r["max_iters"] = ev["max_iters"]
    if "max_usd" in ev:   r["max_usd"]   = ev["max_usd"]
    if "branch" in ev:    r["branch"]    = ev["branch"]
    if "spent" in ev:     r["spent"]     = ev["spent"]
    if "iter" in ev:      r["iter"]      = ev["iter"]
    if "gate" in ev:      r["gate"]      = ev["gate"]

    et = ev.get("event")
    if et == "iter_end":
        r["failing_history"].append(int(ev.get("failing", 0)))
        r["total_checks"] = ev.get("total_checks", r.get("total_checks", 0))
    elif et == "done":
        r["status"] = ev.get("status", "done")
    elif et == "iter_start":
        r["status"] = "running"
    r["updated"] = time.time()

    LOG.append({**ev, "_t": time.time()})
    del LOG[:-60]


async def _broadcast(ev: dict):
    dead = []
    for q in SUBSCRIBERS:
        try:
            q.put_nowait(ev)
        except Exception:
            dead.append(q)
    for q in dead:
        SUBSCRIBERS.discard(q)


@app.post("/event")
async def event(req: Request):
    ev = await req.json()
    _apply(ev)
    await _broadcast(ev)
    _forward(ev)
    return {"ok": True}


@app.get("/state")
async def state():
    return JSONResponse({"runs": list(RUNS.values()), "log": LOG[-30:]})


@app.get("/stream")
async def stream():
    q: asyncio.Queue = asyncio.Queue()
    SUBSCRIBERS.add(q)

    async def gen():
        try:
            yield f"data: {json.dumps({'event':'hello'})}\n\n"
            while True:
                ev = await q.get()
                yield f"data: {json.dumps(ev)}\n\n"
        finally:
            SUBSCRIBERS.discard(q)

    return StreamingResponse(gen(), media_type="text/event-stream")


@app.get("/", response_class=HTMLResponse)
async def index():
    return DASHBOARD_HTML


DASHBOARD_HTML = r"""<!doctype html><html><head><meta charset="utf-8">
<title>JARVIS · agent loops</title>
<style>
  :root{--bg:#0a0e14;--panel:#10161f;--line:#1d2735;--txt:#c8d3e0;--mut:#6b7a8d;
        --cyan:#3ad6e0;--green:#46d27a;--amber:#e6b450;--red:#e2554b;--violet:#9a8cff}
  *{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--txt);
    font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace}
  header{padding:14px 20px;border-bottom:1px solid var(--line);display:flex;
    align-items:center;gap:12px}
  header h1{font-size:15px;margin:0;font-weight:500;letter-spacing:.5px}
  .dot{width:8px;height:8px;border-radius:50%;background:var(--cyan);
    box-shadow:0 0 8px var(--cyan)}
  main{display:grid;grid-template-columns:1fr 340px;gap:0;min-height:calc(100vh - 49px)}
  #cards{padding:18px;display:flex;flex-direction:column;gap:14px}
  .card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
  .crow{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px}
  .agent{font-size:15px;font-weight:500;letter-spacing:.5px}
  .pill{font-size:11px;padding:2px 9px;border-radius:99px;text-transform:uppercase;letter-spacing:.6px}
  .bars{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px;margin:8px 0}
  .lab{font-size:11px;color:var(--mut);margin-bottom:3px;display:flex;justify-content:space-between}
  .track{height:6px;background:#0c1119;border-radius:99px;overflow:hidden}
  .fill{height:100%;border-radius:99px;transition:width .4s}
  .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
  .chip{font-size:11px;padding:2px 8px;border-radius:6px;border:1px solid var(--line)}
  .ok{color:var(--green);border-color:#1d3a28} .bad{color:var(--red);border-color:#3a1f1d}
  .meta{font-size:11px;color:var(--mut);margin-top:8px;display:flex;gap:14px;flex-wrap:wrap}
  aside{background:#0c1119;border-left:1px solid var(--line);padding:14px;overflow:auto;max-height:calc(100vh - 49px)}
  aside h2{font-size:11px;text-transform:uppercase;letter-spacing:1px;color:var(--mut);margin:0 0 10px}
  .ev{font-size:12px;padding:5px 0;border-bottom:1px solid #131b26;color:var(--mut)}
  .ev b{color:var(--txt);font-weight:500}
  .empty{color:var(--mut);padding:40px;text-align:center}
  svg{display:block}
</style></head><body>
<header><span class="dot"></span><h1>JARVIS · agent loops</h1>
  <span id="conn" style="font-size:11px;color:var(--mut);margin-left:auto">connecting…</span></header>
<main>
  <div id="cards"><div class="empty">No active loops. Start one with<br><code>-NotifyUrl http://localhost:8350/event</code></div></div>
  <aside><h2>Event stream</h2><div id="log"></div></aside>
</main>
<script>
const COLOR={running:'--cyan',success:'--green',done:'--green',
  stalled:'--amber',max_iters:'--amber',cost_cap:'--amber',agent_error:'--red',escalated:'--red'};
const runs={};

function spark(h){
  if(!h||!h.length) return '';
  const w=180,ht=28,max=Math.max(...h,1),n=h.length;
  const pts=h.map((v,i)=>`${(i/(Math.max(n-1,1)))*w},${ht-(v/max)*ht}`).join(' ');
  const last=h[h.length-1], col=last===0?'var(--green)':'var(--cyan)';
  return `<svg width="${w}" height="${ht}"><polyline fill="none" stroke="${col}" stroke-width="1.5" points="${pts}"/></svg>`;
}
function bar(v,max,col){const p=max?Math.min(100,(v/max)*100):0;
  return `<div class="track"><div class="fill" style="width:${p}%;background:var(${col})"></div></div>`}

function render(){
  const el=document.getElementById('cards');
  const list=Object.values(runs).sort((a,b)=>b.updated-a.updated);
  if(!list.length){return}
  el.innerHTML=list.map(r=>{
    const c=COLOR[r.status]||'--mut';
    const failing=r.failing_history?.length?r.failing_history[r.failing_history.length-1]:'—';
    const chips=(r.gate||[]).map(g=>`<span class="chip ${g.pass?'ok':'bad'}">${g.name} ${g.pass?'✓':'✗'}</span>`).join('');
    return `<div class="card">
      <div class="crow"><span class="agent" style="color:var(${c})">${r.agent}</span>
        <span class="pill" style="background:var(${c});color:#06090d">${r.status}</span></div>
      <div class="bars">
        <div><div class="lab"><span>iteration</span><span>${r.iter}/${r.max_iters||'∞'}</span></div>${bar(r.iter,r.max_iters,c)}</div>
        <div><div class="lab"><span>spend</span><span>$${(r.spent||0).toFixed(2)}/$${r.max_usd||'∞'}</span></div>${bar(r.spent,r.max_usd,'--violet')}</div>
      </div>
      <div class="lab"><span>checks failing</span><span>${failing}</span></div>${spark(r.failing_history)}
      <div class="chips">${chips}</div>
      <div class="meta"><span>${r.branch||''}</span><span>updated ${timeago(r.updated)}</span></div>
    </div>`}).join('');
}
function timeago(t){if(!t)return'';const s=(Date.now()/1000-t)|0;
  return s<60?s+'s ago':(s/60|0)+'m ago'}
function logline(ev){
  const d=document.getElementById('log');
  const label={iter_start:'started',iter_end:'gate',done:'done'}[ev.event]||ev.event;
  let detail='';
  if(ev.event==='iter_end') detail=`iter ${ev.iter} · ${ev.failing}/${ev.total_checks} failing · $${(ev.spent||0).toFixed(2)}`;
  else if(ev.event==='done') detail=`<b>${ev.status}</b> · $${(ev.spent||0).toFixed(2)}`;
  else if(ev.event==='iter_start') detail=`iter ${ev.iter}`;
  const row=document.createElement('div');row.className='ev';
  row.innerHTML=`<b>${ev.agent||''}</b> ${label} · ${detail}`;
  d.prepend(row); while(d.children.length>40) d.lastChild.remove();
}

async function boot(){
  try{const s=await(await fetch('/state')).json();
    s.runs.forEach(r=>{r.updated=Date.now()/1000;runs[r.run_id]=r});render();}catch(e){}
  const es=new EventSource('/stream');
  es.onopen=()=>document.getElementById('conn').textContent='● live';
  es.onerror=()=>document.getElementById('conn').textContent='reconnecting…';
  es.onmessage=m=>{const ev=JSON.parse(m.data);if(ev.event==='hello')return;
    const rid=ev.run_id||ev.agent;const r=runs[rid]||(runs[rid]={run_id:rid,agent:ev.agent,
      iter:0,spent:0,failing_history:[],gate:[]});
    Object.assign(r,{agent:ev.agent||r.agent,branch:ev.branch||r.branch,
      max_iters:ev.max_iters||r.max_iters,max_usd:ev.max_usd||r.max_usd,
      spent:ev.spent??r.spent,iter:ev.iter??r.iter,gate:ev.gate||r.gate,updated:Date.now()/1000});
    if(ev.event==='iter_end'){r.failing_history.push(+ev.failing||0);r.total_checks=ev.total_checks}
    if(ev.event==='done')r.status=ev.status; if(ev.event==='iter_start')r.status='running';
    render();logline(ev);};
}
setInterval(render,15000); boot();
</script></body></html>"""


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("DASH_PORT", "8350"))
    uvicorn.run(app, host="127.0.0.1", port=port)
