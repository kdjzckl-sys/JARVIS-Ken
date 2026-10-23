"""linkedin_page.py - one page for every ready LinkedIn note. Class C, nothing sends.

Collects areas/network/outbox/*/*.md with channel: linkedin and status: draft-not-sent.
It drops contacts already touched (first_touch), blocked_by, hold_claim or dead, and writes
areas/network/outbox/send-day/LINKEDIN.html: profile link, note, Copy, char count, Sent tick.
Kenneth checks the profile (name + firm) by hand before pasting; LinkedIn is never automated.

After sending: py -3 bin/network/mark_sent.py <ids>
Usage: py -3 bin/career/linkedin_page.py
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from send_day import OUTBOX, ROOT, contact, front, md_body  # noqa: E402

CSS = """:root{--bg:#0f1115;--card:#171a21;--ink:#e8e8ea;--mute:#9aa0aa;--acc:#7aa2ff;--warn:#e0a84a}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,Segoe UI,sans-serif}
main{max-width:760px;margin:0 auto;padding:24px 16px}h1{font-size:20px;margin:0 0 4px}.sub{color:var(--mute);margin:0 0 20px}
.card{background:var(--card);border-radius:10px;padding:16px;margin:0 0 14px;border:1px solid #232733}.card.done{opacity:.45}
.meta{color:var(--mute);font-size:13px}.who{font-weight:600;margin:4px 0}.note{color:var(--warn);font-size:13px}
pre{white-space:pre-wrap;font:14px/1.5 system-ui,Segoe UI,sans-serif;margin:8px 0;color:#d6d7db}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
a.btn,button{background:var(--acc);color:#0b0d12;border:0;border-radius:6px;padding:7px 12px;font-weight:600;cursor:pointer;text-decoration:none;font-size:14px}
button.ghost{background:#2a2f3c;color:var(--ink)}label{color:var(--mute);font-size:14px}"""

JS = """let sent={};try{sent=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(sent))}catch(e){}};
const list=document.getElementById('list');
items.forEach((it,i)=>{const c=document.createElement('div');c.className='card'+(sent[it.id]?' done':'');
c.innerHTML=`<div class="meta">${i+1}. ${it.id} &middot; ${it.chars} chars &middot; send ${it.when||'any'}</div>
<div class="who"></div><div class="note"></div><pre></pre>
<div class="row"><a class="btn" target="_blank" rel="noopener">Open profile</a><button class="ghost cp">Copy note</button>
<label><input type="checkbox" class="ck"> Sent</label></div>`;
c.querySelector('.who').textContent=it.who;c.querySelector('.note').textContent=it.warn||'';
c.querySelector('pre').textContent=it.body;const a=c.querySelector('a');
if(it.url){a.href=it.url}else{a.textContent='No URL: search by hand';a.removeAttribute('href')}
c.querySelector('.cp').onclick=()=>navigator.clipboard.writeText(it.body);
const ck=c.querySelector('.ck');ck.checked=!!sent[it.id];
ck.onchange=()=>{sent[it.id]=ck.checked;save();c.classList.toggle('done',ck.checked)};list.appendChild(c)});"""


def main():
    items, dropped = [], []
    for p in sorted(OUTBOX.glob("*/*.md")):
        if p.name.lower() == "readme.md" or "held" in p.parts:
            continue
        t = p.read_text(encoding="utf-8")
        f = front(t)
        if f.get("channel") != "linkedin" or f.get("status") != "draft-not-sent":
            continue
        cid = f.get("id") or p.stem
        c = contact(cid) or {}
        why = ("already touched" if c.get("first_touch") else "blocked_by" if c.get("blocked_by") else
               "hold_claim" if c.get("hold_claim") else "dead" if c.get("email_dead") else None)
        if why:
            dropped.append((cid, why))
            continue
        body = md_body(t) or ""
        url = f.get("to", "") if f.get("to", "").startswith("http") else ""
        warn = "" if url else "No profile URL on file."
        if "search-index" in t or "search match" in t.lower():
            warn = (warn + " URL from a search match: confirm name and firm before pasting.").strip()
        who = f"{c.get('name') or cid} - {c.get('current_seat') or c.get('title') or ''} - {c.get('firm') or c.get('current_firm') or ''}"
        items.append({"id": cid, "who": who.strip(" -"), "url": url, "body": body, "chars": len(body),
                      "when": f.get("proposed_send", ""), "warn": warn})
    items.sort(key=lambda x: (x["when"] or "9999", x["id"]))
    out = OUTBOX / "send-day" / "LINKEDIN.html"
    out.parent.mkdir(exist_ok=True)
    data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
    out.write_text('<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" '
                   'content="width=device-width,initial-scale=1"><title>LinkedIn notes</title>'
                   f"<style>{CSS}</style></head><body><main><h1>LinkedIn notes: {len(items)} ready</h1>"
                   '<p class="sub">Open the profile, check the name and firm match, paste the note as a '
                   "connection note, tick Sent, then tell OUTCRY which went.</p><div id=\"list\"></div></main>"
                   f'<script>const KEY="li-sent";const items={data};{JS}</script></body></html>', encoding="utf-8")
    print(f"wrote {out}: {len(items)} notes")
    for i in items:
        print(f"  {i['when'] or '-':10} {i['id']:26} {i['chars']:3}c {'URL' if i['url'] else 'NO-URL'} {html.unescape(i['warn'])[:60]}")
    if dropped:
        print("dropped:", ", ".join(f"{a} ({b})" for a, b in dropped))


if __name__ == "__main__":
    main()
