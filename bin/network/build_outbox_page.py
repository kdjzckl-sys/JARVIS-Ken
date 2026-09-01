#!/usr/bin/env python3
"""Build a local launcher page from areas/network/outbox/emails.json.

Why a page of links and not an automated transport: the only recorded run of
the CDP drafter managed 1 of 28 (`bodylen=0 save=no-send`) and stopped. A
prefilled Gmail compose URL has no daemon, no credential, no debug port and no
silent failure -- the window either opens with the text in it or it does not.
Kenneth reviews and presses Send himself, which is the standing rule anyway.

Writes areas/network/outbox/outbox.html -- a LOCAL file, deliberately not
published: it holds 26 real people's addresses and personalized outreach.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import urllib.parse
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "areas" / "network" / "outbox"
TODAY = dt.date.today()


def compose_url(e: dict) -> str:
    q = {
        "view": "cm",
        "fs": "1",
        "to": e["to"],
        "su": e["subject"],
        "body": e["body"] + "\n\n" + e.get("_sig", ""),
    }
    if e.get("cc"):
        q["cc"] = e["cc"]
    return "https://mail.google.com/mail/u/0/?" + urllib.parse.urlencode(q)


def build_card(i: int, e: dict) -> str:
    planned = e.get("planned") or ""
    is_over = bool(planned and planned < TODAY.isoformat())
    days = ""
    if planned:
        try:
            d = (dt.date.fromisoformat(planned) - TODAY).days
            if d < 0:
                days = str(abs(d)) + "d overdue"
            elif d == 0:
                days = "today"
            else:
                days = "in " + str(d) + "d"
        except ValueError:
            days = planned
    badge_cls = "b over" if is_over else "b"
    badge = '<span class="' + badge_cls + '">' + html.escape(days or "undated") + "</span>"

    warn = ""
    if e.get("sender") == "SETON_HALL":
        warn = (
            '<div class="warn">This draft specifies Kenneth&rsquo;s <b>Seton Hall</b> address, '
            "not gmail. Opening it in Gmail sends from the wrong identity &mdash; send this one "
            "from SHU webmail, or change the identity deliberately.</div>"
        )

    cc = ""
    if e.get("cc"):
        cc = '<span class="cc">cc ' + html.escape(e["cc"]) + "</span>"

    return (
        '<article class="card" data-lane="' + html.escape(e["lane"]) + '" '
        'data-over="' + ("1" if is_over else "0") + '" '
        'data-id="' + html.escape(e["id"]) + '">\n'
        "  <header>\n"
        '    <label class="tick"><input type="checkbox" data-sent="'
        + html.escape(e["id"]) + '"><span></span></label>\n'
        '    <div class="who">\n'
        "      <h2>" + str(i) + ". " + html.escape(e["name"]) + "</h2>\n"
        '      <div class="meta"><span class="lane">' + html.escape(e["lane"] or "-") + "</span>\n"
        '        <a href="mailto:' + html.escape(e["to"]) + '">' + html.escape(e["to"]) + "</a>\n"
        "        " + cc + "\n        " + badge + "</div>\n"
        "    </div>\n  </header>\n"
        + warn
        + '  <div class="subj"><span>Subject</span>' + html.escape(e["subject"]) + "</div>\n"
        '  <pre class="body">' + html.escape(e["body"]) + "</pre>\n"
        "  <footer>\n"
        '    <a class="btn go" href="' + html.escape(compose_url(e))
        + '" target="_blank" rel="noopener">Open prefilled in Gmail &rarr;</a>\n'
        '    <button class="btn" data-copy="' + html.escape(e["id"]) + '">Copy body</button>\n'
        '    <span class="src">' + html.escape(e["source"]) + "</span>\n"
        "  </footer>\n</article>"
    )


CSS = """
*{box-sizing:border-box}
body{margin:0;background:#0b0d10;color:#e6e9ee;font:15px/1.6 ui-sans-serif,-apple-system,Segoe UI,system-ui,sans-serif}
.wrap{max-width:860px;margin:0 auto;padding:40px 20px 120px}
h1{font-size:26px;margin:0 0 6px;letter-spacing:-.02em}
.lede{color:#8b95a5;margin:0 0 4px}
.stat{display:flex;gap:28px;margin:26px 0 10px;padding:18px 0;border-top:1px solid #1c2128;border-bottom:1px solid #1c2128;flex-wrap:wrap}
.stat div{min-width:80px}
.stat b{display:block;font-size:24px;font-weight:600;letter-spacing:-.02em}
.stat span{font-size:12px;color:#8b95a5;text-transform:uppercase;letter-spacing:.08em}
.zero b{color:#f0883e}
.filters{display:flex;gap:8px;margin:22px 0;flex-wrap:wrap}
.f{background:#12161c;border:1px solid #232a33;color:#9aa4b2;padding:6px 13px;border-radius:99px;cursor:pointer;font-size:13px}
.f.on{background:#1f6feb;border-color:#1f6feb;color:#fff}
.card{background:#0f1318;border:1px solid #1c2128;border-radius:12px;padding:20px;margin:0 0 16px}
.card.done{opacity:.42}
.card header{display:flex;gap:14px;align-items:flex-start}
.who{flex:1;min-width:0}
h2{font-size:16px;margin:0 0 4px;font-weight:600}
.meta{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:13px}
.meta a{color:#58a6ff;text-decoration:none}
.lane{background:#161b22;border:1px solid #232a33;padding:1px 8px;border-radius:4px;color:#8b95a5;font-size:11px;text-transform:uppercase;letter-spacing:.06em}
.cc{color:#6e7781;font-size:12px}
.b{margin-left:auto;color:#8b95a5;font-size:12px}
.b.over{color:#f0883e;font-weight:600}
.warn{background:#231a10;border:1px solid #5c3d1a;border-radius:8px;padding:10px 13px;margin:14px 0 0;font-size:13px;color:#e3b341}
.subj{margin:16px 0 10px;font-size:14px;font-weight:600}
.subj span{display:block;font-size:11px;color:#6e7781;text-transform:uppercase;letter-spacing:.08em;font-weight:400;margin-bottom:2px}
pre.body{background:#0b0e12;border:1px solid #1c2128;border-radius:8px;padding:16px;margin:0;white-space:pre-wrap;word-wrap:break-word;font:13.5px/1.65 ui-monospace,SFMono-Regular,Consolas,monospace;color:#c9d1d9;max-height:260px;overflow:auto}
footer{display:flex;gap:10px;align-items:center;margin-top:14px;flex-wrap:wrap}
.btn{background:#1a1f26;border:1px solid #2b333d;color:#c9d1d9;padding:8px 14px;border-radius:7px;cursor:pointer;font-size:13px;text-decoration:none;display:inline-block}
.btn:hover{border-color:#3d4854}
.btn.go{background:#1f6feb;border-color:#1f6feb;color:#fff;font-weight:500}
.src{margin-left:auto;color:#4d565f;font-size:11px;font-family:ui-monospace,monospace}
.tick{position:relative;cursor:pointer;padding-top:2px}
.tick input{position:absolute;opacity:0;width:0;height:0}
.tick span{display:block;width:20px;height:20px;border:1.5px solid #2b333d;border-radius:5px;background:#0b0e12}
.tick input:checked+span{background:#238636;border-color:#238636}
.tick input:checked+span::after{content:"";position:absolute;left:7px;top:5px;width:5px;height:10px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.bar{position:fixed;left:0;right:0;bottom:0;background:#12161cf2;backdrop-filter:blur(10px);border-top:1px solid #232a33;padding:14px 20px}
.bar .in{max-width:860px;margin:0 auto;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.bar b{color:#3fb950}
code{background:#161b22;padding:2px 6px;border-radius:4px;font-size:12px;color:#a5d6ff}
"""

JS = """
const K='jarvis-outbox-sent';
let sent = new Set(JSON.parse(localStorage.getItem(K)||'[]'));
function save(){ try{ localStorage.setItem(K, JSON.stringify([...sent])); }catch(e){} }
function refresh(){
  document.getElementById('n').textContent = sent.size;
  document.querySelectorAll('.card').forEach(function(c){
    c.classList.toggle('done', sent.has(c.dataset.id));
  });
}
document.querySelectorAll('[data-sent]').forEach(function(cb){
  cb.checked = sent.has(cb.dataset.sent);
  cb.addEventListener('change', function(){
    if(cb.checked){ sent.add(cb.dataset.sent); } else { sent.delete(cb.dataset.sent); }
    save(); refresh();
  });
});
document.querySelectorAll('[data-copy]').forEach(function(b){
  b.addEventListener('click', function(){
    navigator.clipboard.writeText(BODIES[b.dataset.copy]).then(function(){
      var t=b.textContent; b.textContent='Copied'; setTimeout(function(){b.textContent=t;},1200);
    });
  });
});
document.querySelectorAll('.f').forEach(function(f){
  f.addEventListener('click', function(){
    document.querySelectorAll('.f').forEach(function(x){x.classList.remove('on');});
    f.classList.add('on');
    var v=f.dataset.f;
    document.querySelectorAll('.card').forEach(function(c){
      var show = (v==='all') || (v==='over' && c.dataset.over==='1') || (c.dataset.lane===v);
      c.style.display = show ? '' : 'none';
    });
  });
});
document.getElementById('cmd').addEventListener('click', function(){
  var ids=[...sent];
  var cmd = ids.length ? 'python bin/network/mark_sent.py '+ids.join(' ') : '# tick something first';
  var b=document.getElementById('cmd');
  navigator.clipboard.writeText(cmd).then(function(){
    var t=b.textContent; b.textContent='Copied'; setTimeout(function(){b.textContent=t;},1200);
  });
});
refresh();
"""


def main() -> int:
    data = json.loads((OUT / "emails.json").read_text(encoding="utf-8"))
    sig = data["signature"]
    emails = data["emails"]
    for e in emails:
        e["_sig"] = sig
    emails.sort(key=lambda e: e.get("planned") or "9999-99-99")

    overdue = [e for e in emails if e.get("planned") and e["planned"] < TODAY.isoformat()]
    cards = "\n".join(build_card(i, e) for i, e in enumerate(emails, 1))
    bodies = {e["id"]: e["body"] + "\n\n" + sig for e in emails}

    doc = (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        "<title>Network outbox</title>\n<style>" + CSS + "</style></head><body>\n"
        '<div class="wrap">\n<h1>Network outbox</h1>\n'
        '<p class="lede">' + str(len(emails)) + " email drafts, pulled out of the contact files "
        "and made sendable. Every address appears verbatim in its source file &mdash; none were "
        "constructed.</p>\n"
        '<p class="lede">Gmail opens prefilled. You read it and press Send. '
        "Nothing here sends itself.</p>\n"
        '<div class="stat">\n'
        "  <div><b>" + str(len(emails)) + "</b><span>ready</span></div>\n"
        "  <div><b>" + str(len(overdue)) + "</b><span>overdue</span></div>\n"
        '  <div class="zero"><b>0</b><span>sent ever</span></div>\n'
        "  <div><b>149</b><span>contacts</span></div>\n"
        "</div>\n"
        '<div class="filters">\n'
        '  <button class="f on" data-f="all">All ' + str(len(emails)) + "</button>\n"
        '  <button class="f" data-f="over">Overdue ' + str(len(overdue)) + "</button>\n"
        '  <button class="f" data-f="auctus">auctus</button>\n'
        '  <button class="f" data-f="s-and-t">s-and-t</button>\n'
        '  <button class="f" data-f="college">college</button>\n'
        "</div>\n" + cards + "\n</div>\n"
        '<div class="bar"><div class="in">\n'
        '  <span><b id="n">0</b> ticked as sent</span>\n'
        '  <button class="btn" id="cmd">Copy the mark-sent command</button>\n'
        '  <span class="lede" style="font-size:12px">Run it to stamp '
        "<code>first_touch</code> in the contact files.</span>\n"
        "</div></div>\n"
        "<script>\nconst BODIES = " + json.dumps(bodies, ensure_ascii=False) + ";\n"
        + JS + "</script></body></html>\n"
    )

    (OUT / "outbox.html").write_text(doc, encoding="utf-8")
    print("wrote " + str(OUT / "outbox.html"))
    print("  drafts  : " + str(len(emails)))
    print("  overdue : " + str(len(overdue)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
