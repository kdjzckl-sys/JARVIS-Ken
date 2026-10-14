#!/usr/bin/env python3
"""packet.py - stage 5 of the Reel Studio: the publish packet. Class C. Never posts.

  py -I -B os/forge/reel-studio/packet.py build <reel-id>   gated reel -> outbox/<id>/ + outbox/index.html
  py -I -B os/forge/reel-studio/packet.py sync              mark packets posted from the real stores
  py -I -B os/forge/reel-studio/packet.py index             rebuild outbox/index.html only
  py -I -B os/forge/reel-studio/packet.py unposted <brand>  print the unposted count (the cap input)
  py -I -B os/forge/reel-studio/packet.py reject <id> "<Kenneth's words>"   record his rejection

A packet is everything Kenneth's one-minute step needs, in one folder:
  reel.mp4          the gated file, cover already baked as frame 0
  cover.jpg         the custom cover (IG lets you upload it as well)
  caption.md        exactly what gets pasted: caption, blank line, hashtags. It is also the
                    -Draft that /posted (log-post.ps1 register) snapshots, so the [GT] row
                    contrasts the text that actually went out, and its `(//keyword)` is
                    the attribution key log-post.ps1 extracts.
  first-comment.txt the comment to pin
  packet.json       machine view (keyword, platform, the register command, posted state)
  PACKET.md         the same, readable on any screen

Build refuses unless meta.json status is `gated` AND gates.json says every gate passed
(the judge included), and holds when the brand already has `max_unposted` packets
waiting: the constraint is posting, so the studio never makes more than gets posted.

`sync` is how a packet learns it went out, without a second manual step: an Auctus
packet is posted once areas/content/auctus/performance.jsonl has a row whose
cta_keyword is the packet's keyword; an Alt. Ego packet once
areas/content/altego/performance.jsonl has a row whose `file` names the packet.
"""
import datetime
import glob
import html
import json
import os
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402

PLATFORM_STEP = {
    "linkedin": "Open LinkedIn (personal profile) > Start a post > Video > reel.mp4. Paste the caption. Post.",
    "instagram": "Open Instagram > + > Reel > reel.mp4. Edit cover > Add from camera roll > cover.jpg. Paste the caption. Share.",
}


def place(src, dst):
    """Hard link the gated file into the outbox (same volume: zero extra disk on a box that
    hit 155 MB free on 2026-10-13); copy only if the link is refused."""
    if os.path.exists(dst):
        os.remove(dst)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def packets():
    out = []
    for p in sorted(glob.glob(os.path.join(L.OUTBOX, "*", "packet.json"))):
        pk = L.read_json(p)
        if pk:
            out.append(pk)
    return out


def unposted(brand):
    """Posting slots waiting (the cap input). A packet Kenneth rejected holds no slot. A
    pick-set (N alternatives of which he posts ONE; added 2026-10-14 for his 'try all three')
    holds ONE slot, and none once any member is posted."""
    pks = packets()
    posted_sets = {p["pick_set"] for p in pks if p.get("pick_set") and p.get("posted")}
    slots = set()
    for p in pks:
        if p.get("brand") != brand or p.get("posted") or p.get("rejected"):
            continue
        if p.get("pick_set"):
            if p["pick_set"] not in posted_sets:
                slots.add("set:" + p["pick_set"])
        else:
            slots.add(p.get("id"))
    return len(slots)


def reject(rid, why):
    """Record Kenneth's rejection of a packet: a fact, kept in packet.json. The files stay
    (nothing deleted); the packet stops holding a posting slot and is never offered again."""
    p = os.path.join(L.OUTBOX, rid, "packet.json")
    pk = L.read_json(p)
    if not pk:
        print("packet: no packet %s" % rid)
        return 2
    if pk.get("posted"):
        print("packet: %s is already posted; a rejection after posting is not recorded here" % rid)
        return 2
    pk["rejected"] = {"at": datetime.datetime.now().isoformat(timespec="seconds"), "by": "Kenneth", "why": why}
    L.write_json(p, pk)
    L.write_text(os.path.join(L.OUTBOX, rid, "PACKET.md"),
                 "# REJECTED - do not post\n\nKenneth, %s: %s\n\n" % (pk["rejected"]["at"], why) + packet_md(pk))
    index()
    L.append_event("reject", id=rid, brand=pk.get("brand"), why=why)
    print("packet: %s marked rejected; unposted %s now %d" % (rid, pk.get("brand"), unposted(pk.get("brand"))))
    return 0


def register_cmd(cfg, pk):
    b = cfg["brands"][pk["brand"]]
    hook = pk["hook"].replace('"', "'")
    return b["register"].format(lane=pk.get("lane") or "", hook=hook, duration=pk.get("seconds") or "",
                                mp4=pk["files"]["mp4"], caption_md=pk["files"]["caption_md"],
                                keyword=pk["keyword"], platform=pk["platform"])


def caption_text(spec):
    cap = (spec.get("caption") or "").rstrip()
    tags = " ".join(spec.get("hashtags") or [])
    # An agent sometimes writes the hashtags into the caption AND the hashtags field
    # (2026-10-14, reel A: the pasted caption carried 8 tags). Append only when the caption
    # does not already end with the same tag line.
    if tags and cap.endswith(tags):
        return cap + "\n"
    return cap + ("\n\n" + tags if tags else "") + "\n"


def gate_summary(gates):
    g = gates.get("gates") or []
    passed = sum(1 for x in g if x.get("pass"))
    src = next((x for x in g if x.get("gate") == "sourcing"), {}) or {}
    j = src.get("judge") or {}
    return {"passed": passed, "total": len(g), "figures": src.get("figures"),
            "judge": (j.get("verdict") or "")[:300], "judge_model": j.get("model"), "at": gates.get("at")}


def build(rid):
    cfg = L.config()
    try:
        d = L.reel_dir(rid)
    except ValueError as ex:
        print("packet: %s" % ex)
        return 2
    meta = L.read_json(os.path.join(d, "meta.json"), {}) or {}
    gates = L.read_json(os.path.join(d, "gates.json"), {}) or {}
    spec = L.read_json(os.path.join(d, "spec.json"))
    if not spec or meta.get("status") != "gated" or not gates.get("pass"):
        print("packet: REFUSED - %s is status %r, gates pass=%r; only a reel that cleared all four gates is packed"
              % (rid, meta.get("status"), gates.get("pass")))
        return 2
    if any(not g.get("pass") for g in gates.get("gates", [])) or len(gates.get("gates", [])) != 4:
        print("packet: REFUSED - gates.json does not show four passing gates")
        return 2
    brand = meta["brand"]
    bc = cfg["brands"][brand]
    out_dir = os.path.join(L.OUTBOX, rid)
    set_has_slot = bool(meta.get("pick_set")) and any(
        p.get("pick_set") == meta["pick_set"] and not p.get("rejected") and not p.get("posted") for p in packets())
    if not os.path.exists(out_dir) and not set_has_slot and unposted(brand) >= int(bc["max_unposted"]):
        print("packet: [HOLD] %s already has %d unposted packet(s) (cap %d); post one first"
              % (brand, unposted(brand), bc["max_unposted"]))
        return 5
    for f in ("reel.mp4", "cover.jpg"):
        if not os.path.exists(os.path.join(d, f)):
            print("packet: REFUSED - %s missing (render stage)" % f)
            return 2
    os.makedirs(out_dir, exist_ok=True)
    for f in ("reel.mp4", "cover.jpg"):
        place(os.path.join(d, f), os.path.join(out_dir, f))
    L.write_text(os.path.join(out_dir, "caption.md"), caption_text(spec))
    L.write_text(os.path.join(out_dir, "first-comment.txt"), (meta.get("first_comment") or "").strip() + "\n")
    rel_dir = L.rel(out_dir)
    platform = bc["platforms"][0]
    pk = {
        "id": rid, "brand": brand, "lane": meta.get("lane"), "platform": platform,
        "hook": spec.get("hook"), "keyword": meta.get("keyword"),
        "seconds": (meta.get("render") or {}).get("seconds_after_bake"),
        "first_comment": (meta.get("first_comment") or "").strip(),
        "caption": caption_text(spec),
        "files": {"mp4": rel_dir + "/reel.mp4", "cover": rel_dir + "/cover.jpg",
                  "caption_md": rel_dir + "/caption.md", "first_comment": rel_dir + "/first-comment.txt"},
        "gates": gate_summary(gates),
        "agent": meta.get("agent"), "template_file": meta.get("template_file"),
        "pick_set": meta.get("pick_set"), "angle": meta.get("angle"),
        "created": datetime.datetime.now().isoformat(timespec="seconds"),
        "posted": False, "posted_row": None,
        "never": "The studio never posts. Kenneth posts by hand; LinkedIn and Instagram stay manual by hard rule.",
    }
    pk["register"] = register_cmd(cfg, pk)
    L.write_json(os.path.join(out_dir, "packet.json"), pk)
    L.write_text(os.path.join(out_dir, "PACKET.md"), packet_md(pk))
    meta["status"] = "packed"
    meta["packet"] = rel_dir
    L.write_json(os.path.join(d, "meta.json"), meta)
    index()
    L.append_event("packet", id=rid, brand=brand, keyword=pk["keyword"], platform=platform)
    print("packet: %s -> %s (keyword %s, %s)" % (rid, rel_dir, pk["keyword"], platform))
    return 0


def packet_md(pk):
    g = pk["gates"]
    lines = ["# Post this: %s" % pk["hook"], "",
             "%s / %s lane / %s / keyword `%s` / %ss / gates %d of %d passed" % (
                 pk["brand"], pk.get("lane"), pk["platform"], pk["keyword"], pk.get("seconds"), g["passed"], g["total"]), "",
             "1. %s" % PLATFORM_STEP.get(pk["platform"], "Post reel.mp4 with the caption."),
             "2. Pin the first comment (first-comment.txt).",
             "3. Register it the moment it is live:", "", "       " + pk["register"], "",
             "## Caption", "", pk["caption"].rstrip(), "",
             "## First comment", "", pk["first_comment"], "",
             "Sourcing judge: %s" % (g.get("judge") or "-"), "",
             pk["never"], ""]
    return "\n".join(lines)


# ------------------------------------------------------------------ sync (posted detection)
def sync():
    changed = 0
    stores = {b: L.read_jsonl(L.P("areas", "content", b, "performance.jsonl")) for b in ("auctus", "altego")}
    for p in glob.glob(os.path.join(L.OUTBOX, "*", "packet.json")):
        pk = L.read_json(p)
        if not pk or pk.get("posted"):
            continue
        hit = None
        for r in stores.get(pk["brand"], []):
            if str(r.get("id", "")).startswith("test-"):
                continue
            if pk["brand"] == "auctus" and (r.get("cta_keyword") or "").lower() == (pk.get("keyword") or "").lower():
                hit = r
            if pk["brand"] == "altego" and pk["id"] in str(r.get("file") or ""):
                hit = r
        if hit:
            pk["posted"] = True
            pk["posted_row"] = {"id": hit.get("id"), "posted": hit.get("posted"), "via": hit.get("via")}
            L.write_json(p, pk)
            changed += 1
    index()
    print("packet sync: %d packet(s) newly marked posted; unposted now auctus %d, altego %d"
          % (changed, unposted("auctus"), unposted("altego")))
    return 0


# ------------------------------------------------------------------ the phone page
PAGE = r"""<title>Reel Outbox</title>
<meta name="description" content="Gated reels waiting for Kenneth's one-minute post: video, cover, caption, first comment, keyword.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,500..800&family=IBM+Plex+Sans:wght@400;500&family=IBM+Plex+Mono:wght@400;600&display=swap">
<style>
/* Layout: one column of posting slips, phone first; the keyword is the loudest thing on each slip. */
:root {
  --bg: #f3f2f6; --panel: #ffffff; --ink: #17161d; --muted: #5f5c6e; --rule: #dddae6;
  --auctus: #8a6a26; --altego: #5b3ee6; --ok: #1f7a4d; --hold: #9a5b00;
  --f-display: "Archivo", "Arial Narrow", system-ui, sans-serif;
  --f-body: "IBM Plex Sans", system-ui, -apple-system, "Segoe UI", sans-serif;
  --f-mono: "IBM Plex Mono", ui-monospace, "Cascadia Mono", Consolas, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #0b0b10; --panel: #15141c; --ink: #f1f0f6; --muted: #9a96ad; --rule: #2a2834;
  --auctus: #c8a45c; --altego: #8f78ff; --ok: #4fc58a; --hold: #e0a34a; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #0b0b10; --panel: #15141c; --ink: #f1f0f6; --muted: #9a96ad; --rule: #2a2834;
  --auctus: #c8a45c; --altego: #8f78ff; --ok: #4fc58a; --hold: #e0a34a; color-scheme: dark }
body { background: var(--bg); color: var(--ink); font: 15px/1.5 var(--f-body); }
.wrap { max-width: 34rem; margin: 0 auto; padding-inline: 16px; padding-block: 20px 48px; display: grid; gap: 20px; }
header h1 { font: 800 1.9rem/1.05 var(--f-display); font-stretch: 80%; letter-spacing: -0.01em; margin: 0; text-wrap: balance; }
header p { margin: 6px 0 0; color: var(--muted); font-size: 0.9rem; }
.counts { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; font: 500 0.78rem var(--f-mono); }
.counts span { border: 1px solid var(--rule); border-radius: 999px; padding: 3px 10px; }
.slip { background: var(--panel); border: 1px solid var(--rule); border-radius: 14px; overflow: hidden; display: grid; }
.slip[data-brand="auctus"] { --brand: var(--auctus); }
.slip[data-brand="altego"] { --brand: var(--altego); }
.slip-head { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 12px 14px; border-bottom: 1px solid var(--rule); }
.brand { font: 800 0.8rem var(--f-display); letter-spacing: 0.14em; text-transform: uppercase; color: var(--brand); }
.meta { color: var(--muted); font: 400 0.78rem var(--f-mono); }
.pill { margin-left: auto; font: 600 0.72rem var(--f-mono); text-transform: uppercase; letter-spacing: 0.08em; padding: 2px 9px; border-radius: 999px; border: 1px solid currentColor; }
.pill.ready { color: var(--hold); } .pill.posted { color: var(--ok); }
video { display: block; width: 100%; max-width: 100%; aspect-ratio: 9 / 16; max-height: 70vh; background: #000; object-fit: contain; }
.body { padding: 14px; display: grid; gap: 14px; min-width: 0; }
.hook { font: 700 1.25rem/1.2 var(--f-display); font-stretch: 85%; margin: 0; text-wrap: balance; }
.kw { display: flex; align-items: center; justify-content: space-between; gap: 10px; border: 1px dashed var(--brand); border-radius: 10px; padding: 10px 12px; }
.kw b { font: 600 1.35rem var(--f-mono); color: var(--brand); overflow-wrap: anywhere; }
.kw small { display: block; color: var(--muted); font: 400 0.72rem var(--f-mono); }
.field { display: grid; gap: 6px; min-width: 0; }
.field-head { display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.label { font: 600 0.72rem var(--f-mono); letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
pre { margin: 0; white-space: pre-wrap; overflow-wrap: anywhere; font: 400 0.92rem/1.5 var(--f-body); background: var(--bg); border-radius: 8px; padding: 10px 12px; }
pre.cmd { font: 400 0.78rem/1.45 var(--f-mono); }
button { font: 600 0.78rem var(--f-mono); color: var(--ink); background: transparent; border: 1px solid var(--rule); border-radius: 8px; padding: 6px 12px; cursor: pointer; min-height: 32px; }
button:hover { border-color: var(--brand); }
button:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }
ol { margin: 0; padding-left: 1.2rem; display: grid; gap: 6px; }
.gates { color: var(--muted); font: 400 0.78rem/1.45 var(--f-mono); border-top: 1px solid var(--rule); padding-top: 10px; }
.empty { color: var(--muted); }
footer { color: var(--muted); font-size: 0.8rem; }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style>
<div class="wrap">
<header>
  <h1>Reel Outbox</h1>
  <p>Every reel here cleared readability, motion, brand and sourcing. The studio never posts: you post, paste, pin, then register.</p>
  <div class="counts">__COUNTS__</div>
</header>
__SLIPS__
<footer>Built __BUILT__ by os/forge/reel-studio/packet.py. Cap: a brand gets a new packet only while fewer than its limit sit unposted.</footer>
</div>
<script>
document.addEventListener("click", function (e) {
  var b = e.target.closest("button[data-copy]");
  if (!b) return;
  var el = document.getElementById(b.getAttribute("data-copy"));
  if (!el) return;
  var text = el.textContent;
  var done = function () { var t = b.textContent; b.textContent = "Copied"; setTimeout(function () { b.textContent = t; }, 1400); };
  var fallback = function () { var r = document.createRange(); r.selectNodeContents(el); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = "Selected"; };
  try { navigator.clipboard.writeText(text).then(done, fallback); } catch (err) { fallback(); }
});
</script>
"""

SLIP = r"""<article class="slip" data-brand="__BRAND__" id="__ID__">
  <div class="slip-head"><span class="brand">__BRANDNAME__</span><span class="meta">__LANE__ / __PLATFORM__ / __SECONDS__s</span><span class="pill __PILLCLASS__">__PILL__</span></div>
  <video controls playsinline preload="metadata" poster="__ID__/cover.jpg" src="__ID__/reel.mp4"></video>
  <div class="body">
    <p class="hook">__HOOK__</p>
    <div class="kw"><div><small>CTA keyword, unique to this reel</small><b id="kw-__ID__">__KEYWORD__</b></div><button type="button" data-copy="kw-__ID__">Copy</button></div>
    <div class="field"><div class="field-head"><span class="label">Caption</span><button type="button" data-copy="cap-__ID__">Copy caption</button></div><pre id="cap-__ID__">__CAPTION__</pre></div>
    <div class="field"><div class="field-head"><span class="label">First comment</span><button type="button" data-copy="fc-__ID__">Copy</button></div><pre id="fc-__ID__">__FIRST__</pre></div>
    <div class="field"><span class="label">Steps</span><ol><li>__STEP__</li><li>Pin the first comment.</li><li>Register it the moment it is live (copy the line below to JARVIS or a terminal).</li></ol></div>
    <div class="field"><div class="field-head"><span class="label">Register</span><button type="button" data-copy="reg-__ID__">Copy</button></div><pre class="cmd" id="reg-__ID__">__REGISTER__</pre></div>
    <div class="gates">Gates __GPASS__ of __GTOTAL__ passed __GAT__ / figures checked: __FIG__<br>Sourcing judge (__JMODEL__): __JUDGE__</div>
  </div>
</article>"""


def index():
    pks = packets()
    pks.sort(key=lambda p: (bool(p.get("posted")), p.get("created") or ""), reverse=False)
    live = [p for p in pks if not p.get("posted") and not p.get("rejected")]
    pks = live + sorted([p for p in pks if p.get("posted")], key=lambda p: p.get("created") or "", reverse=True) \
        + [p for p in pks if p.get("rejected") and not p.get("posted")]
    e = html.escape
    slips = []
    for p in pks:
        g = p.get("gates") or {}
        s = SLIP
        rep = {
            "__BRANDNAME__": "Auctus" if p["brand"] == "auctus" else "Alt. Ego",
            "__BRAND__": e(p["brand"]), "__ID__": e(p["id"]), "__LANE__": e(str(p.get("lane"))),
            "__PLATFORM__": e(p["platform"]), "__SECONDS__": e(str(p.get("seconds"))),
            "__PILLCLASS__": "posted" if (p.get("posted") or p.get("rejected")) else "ready",
            "__PILL__": ("Posted %s" % e(str((p.get("posted_row") or {}).get("posted") or ""))) if p.get("posted")
            else ("Rejected: do not post" if p.get("rejected")
                  else ("Pick one of set %s" % e(p["pick_set"]) if p.get("pick_set") else "Ready to post")),
            "__HOOK__": e(p.get("hook") or ""), "__KEYWORD__": e(p.get("keyword") or ""),
            "__CAPTION__": e(p.get("caption") or ""), "__FIRST__": e(p.get("first_comment") or ""),
            "__STEP__": e(PLATFORM_STEP.get(p["platform"], "Post reel.mp4 with the caption.")),
            "__REGISTER__": e(p.get("register") or ""),
            "__GPASS__": e(str(g.get("passed"))), "__GTOTAL__": e(str(g.get("total"))),
            "__GAT__": e(str(g.get("at") or "")), "__FIG__": e(str(g.get("figures"))),
            "__JMODEL__": e(str(g.get("judge_model") or "-")), "__JUDGE__": e(g.get("judge") or "-"),
        }
        for k, v in rep.items():
            s = s.replace(k, v)
        slips.append(s)
    if not slips:
        slips = ['<p class="empty">Nothing waiting. A packet appears here when a reel clears all four gates.</p>']
    counts = " ".join("<span>%s %d unposted</span>" % (b, unposted(b)) for b in ("auctus", "altego"))
    page = (PAGE.replace("__COUNTS__", counts).replace("__SLIPS__", "\n".join(slips))
            .replace("__BUILT__", datetime.datetime.now().strftime("%Y-%m-%d %H:%M")))
    L.write_text(os.path.join(L.OUTBOX, "index.html"), page)
    return 0


def main(argv):
    if len(argv) >= 3 and argv[1] == "build":
        return build(argv[2])
    if len(argv) >= 2 and argv[1] == "sync":
        return sync()
    if len(argv) >= 2 and argv[1] == "index":
        return index()
    if len(argv) >= 4 and argv[1] == "reject":
        return reject(argv[2], argv[3])
    if len(argv) >= 3 and argv[1] == "unposted":
        print(unposted(argv[2]))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
