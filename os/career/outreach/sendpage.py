"""Build a SHU click-to-send page (SEND.html) from one or more draft JSON lists.

Class C, offline. Nothing sends: each card opens a filled-in OWA compose window
(outlook.office.com deeplink) and Kenneth presses Send himself. Afterwards log
what went with `py -3 bin/network/mark_sent.py <ids> --mailbox outlook`
(add --reengage for follow-ups).

Input item fields: id, to, subject, body, and optional batch, verdict, note.
Usage:
  py -3 os/career/outreach/sendpage.py --out <dir>/SEND.html --key <storage-key> a.json [b.json ...]
"""
import argparse
import html
import json
import sys
from pathlib import Path

CSS = """
:root{--bg:#0f1115;--card:#171a21;--ink:#e8e8ea;--mute:#9aa0aa;--acc:#7aa2ff;--warn:#e0a84a}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,Segoe UI,sans-serif}
main{max-width:760px;margin:0 auto;padding:24px 16px}
h1{font-size:20px;margin:0 0 4px}.sub{color:var(--mute);margin:0 0 20px}
.card{background:var(--card);border-radius:10px;padding:16px;margin:0 0 14px;border:1px solid #232733}
.card.done{opacity:.45}
.meta{color:var(--mute);font-size:13px}.subj{font-weight:600;margin:4px 0 8px}
.note{color:var(--warn);font-size:13px;margin:4px 0}
pre{white-space:pre-wrap;font:14px/1.5 system-ui,Segoe UI,sans-serif;margin:8px 0;color:#d6d7db}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
a.btn,button{background:var(--acc);color:#0b0d12;border:0;border-radius:6px;padding:7px 12px;font-weight:600;cursor:pointer;text-decoration:none;font-size:14px}
button.ghost{background:#2a2f3c;color:var(--ink)}
.tag{font-size:12px;padding:2px 6px;border-radius:4px;background:var(--warn);color:#111}
label{color:var(--mute);font-size:14px}
"""

JS = """
let sent={};try{sent=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(sent))}catch(e){}};
const list=document.getElementById('list');
items.forEach((it,i)=>{
 const url='https://outlook.office.com/mail/deeplink/compose?to='+encodeURIComponent(it.to)+'&subject='+encodeURIComponent(it.subject)+'&body='+encodeURIComponent(it.body);
 const c=document.createElement('div');c.className='card'+(sent[it.id]?' done':'');
 const tag=(it.verdict&&it.verdict!=='SEND')?'<span class="tag">'+it.verdict+'</span>':'';
 c.innerHTML=`<div class="meta">${i+1}. ${it.id} &middot; ${it.batch||''} ${tag}</div>
 <div class="meta">To: <span class="to"></span></div><div class="note"></div><div class="subj"></div><pre></pre>
 <div class="row"><a class="btn" target="_blank" rel="noopener">Open in Outlook</a><button class="ghost cp">Copy body</button>
 <label><input type="checkbox" class="ck"> Sent</label></div>`;
 c.querySelector('.to').textContent=it.to;c.querySelector('.subj').textContent=it.subject;
 c.querySelector('.note').textContent=it.note||'';c.querySelector('pre').textContent=it.body;
 c.querySelector('a').href=url;
 c.querySelector('.cp').onclick=()=>navigator.clipboard.writeText(it.body);
 const ck=c.querySelector('.ck');ck.checked=!!sent[it.id];
 ck.onchange=()=>{sent[it.id]=ck.checked;save();c.classList.toggle('done',ck.checked)};
 list.appendChild(c);
});
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--key", required=True, help="localStorage key for the Sent ticks")
    ap.add_argument("--title", default="SHU send queue")
    ap.add_argument("inputs", nargs="+")
    a = ap.parse_args()

    items = []
    for p in a.inputs:
        for d in json.loads(Path(p).read_text(encoding="utf-8")):
            if not d.get("to") or "@" not in d["to"]:
                print(f"SKIP {d.get('id')}: no address", file=sys.stderr)
                continue
            items.append({k: d.get(k, "") for k in ("id", "to", "subject", "body", "batch", "verdict", "note")})

    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    page = (
        '<!doctype html><html><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{html.escape(a.title)}</title><style>{CSS}</style></head><body><main>"
        f"<h1>{html.escape(a.title)}</h1>"
        '<p class="sub">Open in Outlook fills a draft in SHU Outlook on the web. Read it, press Send yourself, '
        "tick Sent, then tell OUTCRY which ones went so they get logged.</p>"
        '<div id="list"></div></main><script>'
        f"const KEY={json.dumps(a.key)};const items={data};{JS}</script></body></html>"
    )
    Path(a.out).write_text(page, encoding="utf-8")
    print(f"wrote {a.out}: {len(items)} cards")


if __name__ == "__main__":
    main()
