#!/usr/bin/env python3
"""
Phase 0 survey builder.

Reads emails from emails/{A,B,C}/<prospect>.md, applies the contamination
controls, builds blinded 2AFC pairs (A-vs-B and A-vs-C), and emits a
self-contained survey.html plus answer_key.json.

Arms:
  A = Kenneth's real past sent mail        (control)
  B = voiceprint from SPOKEN corpus        (treatment / the product)
  C = voiceprint from WRITTEN corpus only  (baseline / every competitor)

Usage:  python build_survey.py [--judges 6] [--seed 42]
"""
import argparse, json, random, re, statistics, sys
from pathlib import Path

ROOT = Path(__file__).parent
EMAILS = ROOT / "emails"
ARMS = ("A", "B", "C")

# Names that must never leak between arms — replaced consistently everywhere.
PLACEHOLDERS = {
    "sender_first": "Alex",
    "sender_full": "Alex Rivera",
    "company": "Northbridge",
}


def load_arm(arm):
    d = EMAILS / arm
    if not d.is_dir():
        sys.exit(f"missing directory: {d}\nCreate emails/A, emails/B, emails/C "
                 f"with one <prospect-slug>.md per email.")
    out = {}
    for f in sorted(d.glob("*.md")):
        out[f.stem] = f.read_text(encoding="utf-8").strip()
    if not out:
        sys.exit(f"no .md files in {d}")
    return out


def strip_frontmatter(t):
    return re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S).strip()


def scrub(text, sender_names):
    """Remove artifacts that leak the arm without saying anything about voice."""
    t = strip_frontmatter(text)
    # Kill signature blocks / sign-offs that identify the sender.
    t = re.sub(r"\n\s*(--+|—)\s*\n.*$", "", t, flags=re.S)
    t = re.sub(r"\n(Best|Thanks|Regards|Cheers|Best regards)[,.]?\s*\n+.*$", "",
               t, flags=re.S | re.I)
    # Quoted threads and disclaimers.
    t = re.sub(r"\n>.*", "", t)
    t = re.sub(r"(?i)\n(sent from my|this email and any attachments).*$", "", t, flags=re.S)
    # Consistent sender-name placeholders across all arms.
    for n in sorted(sender_names, key=len, reverse=True):
        if n:
            t = re.sub(re.escape(n), PLACEHOLDERS["sender_full"]
                       if " " in n else PLACEHOLDERS["sender_first"], t, flags=re.I)
    # Markdown headers used by the agent drafts but never by real mail.
    t = re.sub(r"^#{1,6}\s.*$", "", t, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def length_report(arms):
    """Length is the loudest non-voice tell. Warn loudly if arms diverge."""
    print("\n  length check (words)")
    means = {}
    for a in ARMS:
        w = [len(v.split()) for v in arms[a].values()]
        means[a] = statistics.mean(w)
        print(f"    arm {a}: mean {means[a]:6.1f}  median {statistics.median(w):6.1f}  "
              f"min {min(w)}  max {max(w)}")
    spread = (max(means.values()) - min(means.values())) / min(means.values())
    if spread > 0.15:
        print(f"\n  !! arms differ by {spread*100:.0f}% in mean length.")
        print("     Judges will read length, not voice. Normalize before running —")
        print("     regenerate the long arm with an explicit word-count target.")
    else:
        print(f"    OK — spread {spread*100:.0f}% (<15%)")
    return spread


def build(judges, seed, sender_names):
    rng = random.Random(seed)
    arms = {a: {k: scrub(v, sender_names) for k, v in load_arm(a).items()} for a in ARMS}

    shared = set(arms["A"]) & set(arms["B"]) & set(arms["C"])
    if not shared:
        sys.exit("no prospect slugs common to all three arms — filenames must match across A/B/C")
    print(f"  {len(shared)} prospects present in all three arms")
    length_report(arms)

    items, key = [], []
    for prospect in sorted(shared):
        for other in ("B", "C"):
            # Counterbalance: A appears left on half the items.
            a_left = rng.random() < 0.5
            left, right = ("A", other) if a_left else (other, "A")
            item_id = f"{prospect}__A_vs_{other}"
            items.append({
                "id": item_id,
                "left": arms[left][prospect],
                "right": arms[right][prospect],
            })
            key.append({"id": item_id, "prospect": prospect, "comparison": f"A_vs_{other}",
                        "correct": "left" if a_left else "right", "ai_arm": other})

    rng.shuffle(items)
    (ROOT / "answer_key.json").write_text(
        json.dumps({"seed": seed, "judges": judges, "key": key}, indent=2), encoding="utf-8")

    html = HTML.replace("__ITEMS__", json.dumps(items))
    (ROOT / "survey.html").write_text(html, encoding="utf-8")

    print(f"\n  wrote survey.html   ({len(items)} items, ~{len(items)*40}s per judge)")
    print(f"  wrote answer_key.json")
    print(f"\n  Send survey.html to {judges} judges who know how Kenneth writes.")
    print("  Do NOT tell them how many arms exist or that two generators are in play.")


HTML = """<!doctype html><meta charset=utf-8><title>Which one did he write?</title>
<style>
 :root{--bg:#0f1115;--fg:#e6e8ec;--mut:#8b93a1;--line:#252a33;--acc:#4f8cff}
 *{box-sizing:border-box}
 body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,Segoe UI,sans-serif;padding:32px 20px 80px}
 .wrap{max-width:940px;margin:0 auto}
 h1{font-size:19px;margin:0 0 6px} p.sub{color:var(--mut);margin:0 0 28px;font-size:14px}
 .prog{color:var(--mut);font-size:13px;margin-bottom:14px}
 .pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}
 @media(max-width:760px){.pair{grid-template-columns:1fr}}
 .card{border:1px solid var(--line);border-radius:10px;padding:18px;background:#151922;cursor:pointer;white-space:pre-wrap;transition:.12s}
 .card:hover{border-color:var(--acc);transform:translateY(-2px)}
 .lab{color:var(--mut);font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:10px}
 #done{display:none;text-align:center;padding:40px 0}
 textarea{width:100%;height:150px;background:#151922;color:var(--fg);border:1px solid var(--line);border-radius:8px;padding:12px;font:12px/1.5 ui-monospace,monospace}
 button{background:var(--acc);color:#fff;border:0;border-radius:8px;padding:11px 20px;font-size:14px;cursor:pointer;margin-top:12px}
</style>
<div class=wrap>
 <h1>Which one did Kenneth write?</h1>
 <p class=sub>One of each pair was written by Kenneth. The other wasn't. Go with your gut — don't overthink it, and don't go back.</p>
 <div id=app></div>
 <div id=done>
   <h1>Done — thank you.</h1>
   <p class=sub>Copy everything below and send it back to Kenneth.</p>
   <textarea id=out readonly></textarea>
   <button onclick="navigator.clipboard.writeText(document.getElementById('out').value);this.textContent='Copied'">Copy</button>
 </div>
</div>
<script>
const items=__ITEMS__;let i=0;const res=[];
const app=document.getElementById('app');
function render(){
 if(i>=items.length){
   app.style.display='none';document.getElementById('done').style.display='block';
   document.getElementById('out').value=JSON.stringify(res);return;
 }
 const it=items[i];
 app.innerHTML=`<div class=prog>${i+1} of ${items.length}</div><div class=pair>
   <div class=card data-s=left><div class=lab>Option A</div>${esc(it.left)}</div>
   <div class=card data-s=right><div class=lab>Option B</div>${esc(it.right)}</div></div>`;
 app.querySelectorAll('.card').forEach(c=>c.onclick=()=>{
   res.push({id:it.id,choice:c.dataset.s});i++;render();window.scrollTo(0,0);});
}
function esc(s){const d=document.createElement('div');d.textContent=s;return d.innerHTML}
render();
</script>"""


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--judges", type=int, default=6)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--names", default="Kenneth Lionel,Kenneth,Lionel,Auctus",
                   help="comma-separated sender/company names to placeholder out")
    a = p.parse_args()
    build(a.judges, a.seed, [n.strip() for n in a.names.split(",")])
