#!/usr/bin/env python3
"""Build the apply board (APPLY.html): every ready application, one card each, Kenneth clicks Submit.

    py -3 bin/career/apply_board.py            # writes areas/career/apply-board/APPLY.html + board.json
    py -3 bin/career/apply_board.py --print    # also print the rows to stdout

Class C, offline: no LLM, no network, no keys. Nothing submits. Each card carries the apply link,
the resume PDF path, and every pasteable block of the role's `## Packet` section with its own copy
button, in packet order. Kenneth opens the portal, pastes, attaches, attests and submits himself.

WHY THIS EXISTS. The "middle path" in os/career/proposals/2026-10-21-auto-apply-permission.md,
chosen by Kenneth 2026-10-28 over a board on auto-submit: keep the human click, remove every
other piece of friction. The proven shape is the S&T send page (os/career/outreach/sendpage.py):
38 finished packets sat unsent for weeks because each one lived in a separate file with no
single surface to work them from. This is that surface for applications.

Qualifying rows use the same scope rules as the queue, never a parallel copy of them:
queue_query.why_excluded (status open, track gate, seat gate, score >= 70, close not past),
plus packet: drafted, applied: empty, eligible not "no". Undated rows go in their own section.
Packet text is copied, never rewritten: only markdown markers (**, leading >) are stripped.
"""
import argparse
import datetime
import html
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import queue_query as qq  # noqa: E402  why_excluded = the one scope rule (track + seat + score + date)
import seat_gate          # noqa: E402  split() = the 50/25/25 count (Kenneth, 2026-10-13)

ROOT = HERE.parents[1]
OUT_DIR = ROOT / "areas" / "career" / "apply-board"
STORAGE_KEY = "jarvis-apply-board-v1"


def today_et():
    """ET calendar day, never UTC (the 'today was UTC' bug, lib/day.mjs)."""
    try:
        from zoneinfo import ZoneInfo
        return datetime.datetime.now(ZoneInfo("America/New_York")).date()
    except Exception:  # no tzdata on this box: the local clock is ET
        return datetime.date.today()


# ---------------------------------------------------------------- packet parsing

def packet_section(text):
    """The body of `## Packet`, up to the next level-2 heading. Empty string if absent."""
    m = re.search(r"^## Packet[^\n]*\n", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## (?!#)", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def clean(s):
    """Strip markdown markers for pasting. Words are untouched."""
    lines = [re.sub(r"^>\s?", "", ln) for ln in s.strip().splitlines()]
    out = "\n".join(lines).replace("**", "")
    out = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"\1", out)  # *italic*
    return out.strip()


RESUME_DIR = pathlib.Path(r"C:\Users\lionelke\Downloads\resume-2026-08")


def cv_path(pk):
    """The resume PDF a packet names. Older packets give a bare filename plus the folder."""
    m = re.search(r"`([^`]*?\.pdf)`", pk, re.I)
    if not m:
        return ""
    p = pathlib.PureWindowsPath(m.group(1))
    return str(p if p.is_absolute() else RESUME_DIR / p.name)


def list_items(body):
    """`- x`, `* x` and `1. x` items, with wrapped continuation lines folded in."""
    items = []
    for ln in body.splitlines():
        m = re.match(r"^(?:[-*]|\d+\.)\s+(.*)$", ln)
        if m:
            items.append(m.group(1))
        elif items and ln.startswith((" ", "\t")) and ln.strip():
            items[-1] += " " + ln.strip()
    return [clean(t) for t in items]


def split_paragraphs(body):
    return [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]


def parse_packet(text):
    """Packet -> ordered blocks. Each block: {title, kind, items:[{label, text}]}.

    kind: missing (checklist) | answers (one copy per Q) | copy (one copy for the whole block)
    | info (shown, not a paste target: header, where to apply, referral, CV/ATS).
    """
    pk = packet_section(text)
    blocks, meta = [], {"time_to_submit": "", "cv_path": cv_path(pk)}
    m = re.search(r"(?i)time to submit:?\s*\**\s*([^.*\n(]+)", pk)
    if m:
        meta["time_to_submit"] = m.group(1).strip()
    # Two packet generations: 10-27+ uses ### per block, pre-10-20 nests #### under one ###.
    parts = re.split(r"^#{3,4} +(.+)$", pk, flags=re.M)
    if parts[0].strip():
        blocks.append({"title": "Notes", "kind": "info", "items": [{"label": "", "text": clean(parts[0])}]})
    for i in range(1, len(parts) - 1, 2):
        title, body = parts[i].strip(), parts[i + 1].strip()
        low = title.lower().replace("’", "'")
        if not body:
            continue
        if low.startswith("what's missing") or low.startswith("what is missing"):
            items = list_items(body)
            blocks.append({"title": title, "kind": "missing", "items": [{"label": "", "text": t} for t in items]})
        elif low.startswith("short-answer bank"):
            items = []
            for para in split_paragraphs(body):
                m = re.match(r"\*\*(.+?)\*\*\s*(.*)$", para, re.S)
                if m and "**" not in m.group(2):
                    items.append({"label": clean(m.group(1)), "text": clean(m.group(2))})
                else:  # a facts line with several bold labels: one paste unit
                    items.append({"label": "", "text": clean(para)})
            blocks.append({"title": title, "kind": "answers", "items": items})
        elif low.startswith("availability line"):
            m = re.search(r"\*\"(.+?)\"\*", body, re.S)
            blocks.append({"title": title, "kind": "copy" if m else "info",
                           "items": [{"label": "", "text": m.group(1) if m else clean(body)}]})
        elif re.match(r"(header|where to apply|referral|cv variant|the one-liner)", low):
            blocks.append({"title": title, "kind": "info", "items": [{"label": "", "text": clean(body)}]})
        else:  # cover letter, statement, tailored bullets, anything new hunter adds
            blocks.append({"title": title, "kind": "copy", "items": [{"label": "", "text": clean(body)}]})
    return blocks, meta


# ---------------------------------------------------------------- selection

def ready(r):
    """None if the role belongs on the board, else why not."""
    if str(r.get("packet", "")).strip() != "drafted":
        return "packet=%s" % (r.get("packet", "") or "(empty)")
    if str(r.get("applied", "")).strip():
        return "applied=%s" % r.get("applied")
    if str(r.get("eligible", "")).strip().strip("\"'").lower() == "no":
        return "eligible=no"
    why = qq.why_excluded(r)
    if why and why.startswith("closes=") and "not a date" in why:
        return None  # undated: on the board, in its own section
    return why


def build(roles, today):
    rows = []
    for r in roles:
        if ready(r) is not None:
            continue
        text = pathlib.Path(r["_path"]).read_text(encoding="utf-8", errors="replace")
        blocks, meta = parse_packet(text)
        c = r["_closes"]
        rows.append({
            "slug": r["_slug"],
            "employer": r.get("employer", ""),
            "role": r.get("role", ""),
            "closes": c.isoformat() if c else "",
            "safe": (c - datetime.timedelta(days=1)).isoformat() if c else "",
            "days": (c - today).days if c else None,
            "work_mode": r.get("work_mode", ""),
            "pay": seat_gate.pay_class(r),
            "insight": r.get("program", "") == "insight",
            "score": r["_score"],
            "apply_url": r.get("apply_url", ""),
            "time_to_submit": meta["time_to_submit"],
            "cv_path": meta["cv_path"],
            "file": str(pathlib.Path(r["_path"]).relative_to(ROOT)).replace("\\", "/"),
            "blocks": blocks,
        })
    dated = sorted([x for x in rows if x["closes"]], key=lambda x: (x["closes"], -x["score"]))
    undated = sorted([x for x in rows if not x["closes"]], key=lambda x: -x["score"])
    return dated, undated


# ---------------------------------------------------------------- render

CSS = """
:root{--bg:#0f1115;--card:#171a21;--ink:#e8e8ea;--mute:#9aa0aa;--acc:#7aa2ff;--warn:#e0a84a;--hot:#ff7a7a}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,Segoe UI,sans-serif}
main{max-width:820px;margin:0 auto;padding:24px 16px}
h1{font-size:20px;margin:0 0 4px}.sub{color:var(--mute);margin:0 0 6px}
.banner{border:1px solid var(--warn);color:var(--warn);border-radius:8px;padding:8px 12px;margin:12px 0 18px;font-weight:600}
h2{font-size:16px;margin:26px 0 10px;color:var(--mute)}
.card{background:var(--card);border-radius:10px;padding:16px;margin:0 0 14px;border:1px solid #232733}
.card.done{opacity:.45}
.top{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}
.emp{font-weight:700}.meta{color:var(--mute);font-size:13px}
.days{font-weight:700;white-space:nowrap}.days.hot{color:var(--hot)}
.miss{background:#2a2414;border:1px solid var(--warn);border-radius:8px;padding:8px 12px;margin:10px 0}
.miss b{color:var(--warn)}.miss label{display:block;margin:4px 0;font-size:14px}
details{margin:6px 0;border-top:1px solid #232733;padding-top:6px}
summary{cursor:pointer;color:var(--acc);font-size:14px}
.item{margin:8px 0}.q{font-size:13px;color:var(--mute);margin-bottom:2px}
pre{white-space:pre-wrap;font:14px/1.5 system-ui,Segoe UI,sans-serif;margin:4px 0;color:#d6d7db;background:#12151b;padding:8px;border-radius:6px}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:8px 0}
a.btn,button{background:var(--acc);color:#0b0d12;border:0;border-radius:6px;padding:6px 11px;font-weight:600;cursor:pointer;text-decoration:none;font-size:13px}
button.ghost{background:#2a2f3c;color:var(--ink)}
code{font-size:12px;color:var(--mute);word-break:break-all}
"""

JS = """
let done={};try{done=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(done))}catch(e){}};
function copy(t,b){const ok=()=>{const o=b.textContent;b.textContent='Copied';setTimeout(()=>b.textContent=o,1200)};
 if(navigator.clipboard&&window.isSecureContext!==false){navigator.clipboard.writeText(t).then(ok,()=>fb(t,ok))}else fb(t,ok)}
function fb(t,ok){const a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();
 try{document.execCommand('copy');ok()}catch(e){}a.remove()}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function card(it){
 const d=document.createElement('div');d.className='card'+(done[it.slug]?' done':'');
 const hot=it.days!==null&&it.days<=7;
 let h='<div class="top"><div><div class="emp">'+esc(it.employer)+'</div><div>'+esc(it.role)+'</div>'
  +'<div class="meta">'+esc(it.work_mode||'mode ?')+' &middot; '+esc(it.insight?'insight':it.pay)
  +(it.time_to_submit?' &middot; '+esc(it.time_to_submit):'')+' &middot; score '+it.score+'</div></div>'
  +'<div class="days'+(hot?' hot':'')+'">'+(it.closes?(it.days+'d &middot; closes '+it.closes+'<div class="meta">submit by '+it.safe+' evening</div>'):'undated')+'</div></div>';
 const miss=it.blocks.filter(b=>b.kind==='missing');
 miss.forEach(b=>{h+='<div class="miss"><b>Only you can supply</b>';b.items.forEach(x=>{h+='<label><input type="checkbox"> '+esc(x.text)+'</label>'});h+='</div>'});
 h+='<div class="row">'+(it.apply_url?'<a class="btn" target="_blank" rel="noopener" href="'+esc(it.apply_url)+'">Open portal</a>':'')
  +(it.cv_path?'<button class="ghost" data-c="'+esc(it.cv_path)+'">Copy resume path</button>':'')
  +'<button class="ghost mark">'+(done[it.slug]?'Unmark':'Mark submitted')+'</button></div>'
  +(it.cv_path?'<div><code>'+esc(it.cv_path)+'</code></div>':'');
 it.blocks.filter(b=>b.kind!=='missing').forEach(b=>{
  h+='<details'+(b.kind==='info'?'':' open')+'><summary>'+esc(b.title)+'</summary>';
  b.items.forEach(x=>{h+='<div class="item">'+(x.label?'<div class="q">'+esc(x.label)+'</div>':'')+'<pre>'+esc(x.text)+'</pre>'
   +(b.kind==='info'?'':'<button class="ghost" data-c="'+esc(x.text)+'">Copy</button>')+'</div>'});
  h+='</details>'});
 h+='<div class="meta">Source: <code>'+esc(it.file)+'</code></div>';
 d.innerHTML=h;
 d.querySelectorAll('button[data-c]').forEach(b=>b.onclick=()=>copy(b.getAttribute('data-c'),b));
 d.querySelector('.mark').onclick=()=>{done[it.slug]=!done[it.slug];if(!done[it.slug])delete done[it.slug];save();d.replaceWith(card(it))};
 return d}
const L=document.getElementById('dated');DATED.forEach(it=>L.appendChild(card(it)));
const U=document.getElementById('undated');UNDATED.forEach(it=>U.appendChild(card(it)));
"""


def render(dated, undated, split, today):
    hot = sum(1 for x in dated if x["days"] is not None and x["days"] <= 7)
    counted = len(split["remote"]) + len(split["hybrid"]) + len(split["in-person"])
    split_line = "Split (paid or insight only) vs 50/25/25: %d remote / %d hybrid / %d in-person%s" % (
        len(split["remote"]), len(split["hybrid"]), len(split["in-person"]),
        ("; %d unverified pay, not counted" % len(split["unverified-pay"])) if split["unverified-pay"] else "")
    data = lambda rows: json.dumps(rows, ensure_ascii=False).replace("</", "<" + "\\/")
    return ("<!doctype html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            "<title>Apply board</title><style>%s</style></head><body><main>"
            "<h1>Apply board, %s</h1>"
            "<p class=sub>%d ready with a close date, %d closing within 7 days, %d undated. %s.</p>"
            "<div class=banner>You submit every one of these. Nothing on this page submits anything.</div>"
            "<p class=sub>Mark submitted only remembers it in this browser. The role file's <code>applied:</code> "
            "is set by you or a session, never by this page.</p>"
            "<h2>By close date</h2><div id=dated></div><h2>Undated</h2><div id=undated></div>"
            "</main><script>const KEY=%s;const DATED=%s;const UNDATED=%s;%s</script></body></html>"
            ) % (CSS, today.isoformat(), len(dated), hot, len(undated), html.escape(split_line),
                 json.dumps(STORAGE_KEY), data(dated), data(undated), JS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--print", action="store_true")
    a = ap.parse_args()
    today = today_et()
    qq.TODAY = today  # the queue's date rule, on the ET day
    roles = qq.load()
    dated, undated = build(roles, today)
    split = seat_gate.split(roles, [x["slug"] for x in dated + undated])
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "APPLY.html").write_text(render(dated, undated, split, today), encoding="utf-8")
    (OUT_DIR / "board.json").write_text(json.dumps(
        {"generated": today.isoformat(), "dated": dated, "undated": undated,
         "split": {k: len(v) for k, v in split.items()}}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("APPLY BOARD: %d dated, %d undated -> %s" % (len(dated), len(undated), OUT_DIR / "APPLY.html"))
    print("  split remote/hybrid/in-person/unverified-pay: %d/%d/%d/%d" % tuple(
        len(split[k]) for k in ("remote", "hybrid", "in-person", "unverified-pay")))
    if a.print:
        for x in dated:
            print("  %s %3sd  %-48s %s blocks=%d cv=%s" % (x["closes"], x["days"], x["slug"],
                  x["time_to_submit"] or "?", len(x["blocks"]), "y" if x["cv_path"] else "N"))
        for x in undated:
            print("  undated      %-48s blocks=%d cv=%s" % (x["slug"], len(x["blocks"]), "y" if x["cv_path"] else "N"))


if __name__ == "__main__":
    main()
