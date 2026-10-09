"""Build the Alt. Ego post pack and the slate's order block from plan-14d.json.

Class C: stdlib only, no model call, nothing leaves the box, nothing posts.

  python -I os/altego/marketing/postpack.py                    # day 1 = plan default
  python -I os/altego/marketing/postpack.py --day1 2026-10-11  # the deploy slipped: dates move, tags don't
  python -I os/altego/marketing/postpack.py --dry-run

What it does:
  1. Takes each day's lane -> slot from os/altego/cadence/daily.py slot_order (the tool's rotation, not a copy of it).
  2. Checks every tag against the site's ?via= pattern, checks that tags are unique, and checks that @altdotego
     tags rise in slot order (the order `daily.py post` assigns them in).
  3. COPIES (never moves) each finished file to <out>/dNN-<lane>-<slug>.<ext>. A slot with no file is listed
     as MISSING. Nothing is rendered or generated to fill a gap.
  4. Writes <out>/README.txt (order, caption, tag and register line per slot), then rewrites the block
     between <!-- order:start --> and <!-- order:end --> in the slate.
"""
import argparse, importlib.util, json, os, re, shutil, sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PLAN = os.path.join(HERE, "plan-14d.json")
SLATE = os.path.join(HERE, "2026-10-09-to-15-slate.md")
OUT = os.path.join(os.path.expanduser("~"), "Downloads", "altego-post-pack")
DAILY = os.path.join(ROOT, "os", "altego", "cadence", "daily.py")
VIA_RE = re.compile(r"^([a-z0-9]{2,16})-ep([1-9][0-9]{0,2})$")
LANE_NAME = {"d2c": "D2C", "meme": "MEME", "founder": "FOUNDER"}
WHERE = {"altdotego": "@altdotego", "kenneth": "Kenneth's PERSONAL Instagram"}
DOW = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load_daily():
    spec = importlib.util.spec_from_file_location("daily", DAILY)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    if not hasattr(m, "slot_order"):
        sys.exit("daily.py has no slot_order(); the cadence tool changed, so update postpack.py to match")
    return m


def build(plan, day1, daily):
    cfg = json.load(open(os.path.join(ROOT, "os", "altego", "cadence", "config.json"), encoding="utf-8-sig"))
    cfg = dict(cfg, start=day1.isoformat())
    slot_rank = {s: i for i, s in enumerate(cfg["slots"])}
    days, seen = {}, set()
    for s in plan["slots"]:
        m = VIA_RE.match(s["tag"])
        if not m:
            sys.exit(f"tag {s['tag']} doesn't match the site's <source>-ep<N> pattern; it would count 0")
        if s["tag"] in seen:
            sys.exit(f"tag {s['tag']} is used twice")
        seen.add(s["tag"])
        d = day1 + timedelta(days=s["day"] - 1)
        s = dict(s, date=d, slot=daily.slot_order(cfg, d)[s["lane"]])
        days.setdefault(s["day"], []).append(s)
    for k, ss in days.items():
        ss.sort(key=lambda x: slot_rank[x["slot"]])
        if sorted(x["lane"] for x in ss) != sorted(daily.LANES):
            sys.exit(f"day {k} doesn't have exactly one slot per lane")
    alt = [x for k in sorted(days) for x in days[k] if x["account"] == "altdotego"]
    nums = [int(VIA_RE.match(x["tag"]).group(2)) for x in alt]
    if nums != sorted(nums):
        sys.exit("@altdotego tags don't rise in slot order; daily.py would assign different ones")
    return days


def dest_name(s):
    if not s.get("src"):
        return None
    ext = os.path.splitext(s["src"])[1].lstrip(".") or "mp4"
    return f"d{s['day']:02d}-{s['lane']}-{s['slug']}.{ext}"


def register_line(s):
    acct = " --account kenneth" if s["account"] == "kenneth" else ""
    hook = s.get("hook") or "<frame-1 text, verbatim>"
    dur = f" --duration {s['secs']}" if s.get("secs") else " --duration <s>"
    f = f" --file {s['src']}" if s.get("src") else ""
    return (f'python -I os/altego/cadence/daily.py post --lane {s["lane"]}{acct} --via {s["tag"]} '
            f'--hook "{hook}"{dur}{f}')


def readme(days, counts, day1):
    L = []
    w = L.append
    w("ALT. EGO POST PACK - days 1-14, three lanes a day")
    w(f"Built by PRISM with os/altego/marketing/postpack.py from plan-14d.json. Day 1 = {day1.isoformat()}.")
    w("Plan of record: os/altego/marketing/2026-10-09-to-15-slate.md")
    w("Founder shoot cards: os/altego/brand-books-lab/DAILY-14.md")
    w("")
    w("NOTHING HERE POSTS OR SCHEDULES ITSELF. You post every reel by hand.")
    w("These files are COPIES. The originals stay in os/altego/reels/.")
    w("")
    w("WHERE EACH LANE POSTS")
    w("  D2C + MEME  -> @altdotego.   Bio link / Story sticker: www.alt-ego.org/?via=altdotego-epN")
    w("  FOUNDER     -> your PERSONAL Instagram (your call, 2026-10-09).")
    w("                 Bio link / Story sticker: www.alt-ego.org/?via=kenneth-epN, where N = the script number.")
    w("  Founder numbers come from a different account than D2C and meme, so founder-vs-meme is an")
    w("  account gap as much as a format gap. Don't read it as a format test.")
    w("")
    w("BEFORE DAY 1 (these are yours; nothing works around them)")
    w("  1. WEB DEPLOY. Fast-forward beta/friends-2026-10-05 to integ/gtm-2026-10-08 @ 3225d8d (ANVIL web SHIP),")
    w("     then Render -> Manual Deploy. Checked 2026-10-09: the live www.alt-ego.org has no ?via= capture yet,")
    w("     so every tag below counts 0 until this ships.")
    w("     Check: ALTEGO_ADMIN_TOKEN=... node os/altego/attribution/via-e2e.mjs https://www.alt-ego.org test-ep999")
    w("  2. @altdotego -> Professional account (Creator or Business). No insights = nothing to record at 24h/72h/7d.")
    w("  3. Your personal Instagram -> Professional account too. Same reason, for the founder lane.")
    w("  If the deploy isn't live on Day 1, push every day back and keep the order. Then rebuild this file:")
    w("     python -I os/altego/marketing/postpack.py --day1 YYYY-MM-DD   (dates move; tags and order don't)")
    w("")
    w("THE ROUTINE, EVERY REEL (about 3 minutes)")
    w("  1. Point that account's bio link at the reel's tag, and post a Story with a link sticker to the same tag.")
    w("     The Story is the clean per-reel number: @altdotego posts two reels a day on one bio link.")
    w("  2. Upload the file. Pick the cover frame listed. Keep the original audio; don't add a trending track.")
    w("  3. Paste the caption.")
    w("  4. Run the 'register' line from the repo root. Use it INSTEAD of /posted, never both.")
    w("  5. Once a day: python -I os/altego/cadence/daily.py due   (prints the 24h / 72h / 7d snapshots that are due)")
    w("")
    tot = counts["ready"] + counts["missing"]
    w(f"FILES: {counts['ready']} of {tot} slots have a finished file in this folder. {counts['missing']} are MISSING:")
    w(f"       {counts['missing_founder']} founder (you film these), {counts['missing_d2c']} D2C and {counts['missing_meme']} meme (not made yet).")
    w("       Nothing was rendered or generated to fill a gap.")
    w("")
    for k in sorted(days):
        d = days[k][0]["date"]
        w("=" * 78)
        w(f"DAY {k} - {DOW[d.weekday()]} {d.isoformat()}")
        w("=" * 78)
        for s in days[k]:
            name = dest_name(s)
            head = f"  {s['slot'].upper():<8} {LANE_NAME[s['lane']]:<8} {WHERE[s['account']]}"
            w(head)
            if name and s.get("_copied"):
                meta = ", ".join(x for x in [f"{s['secs']}s" if s.get("secs") else "", s.get("grade", "")] if x)
                w(f"           file:    {name}  ({meta})")
                w(f"           cover:   {s.get('cover', '-')}")
            elif s["lane"] == "founder":
                w(f"           file:    MISSING - you film it: {s.get('film', '')}")
            else:
                w(f"           file:    MISSING - not made yet. Plan: {s.get('plan', '')}")
            w(f"           tag:     {s['tag']}  ->  www.alt-ego.org/?via={s['tag']}")
            if s.get("caption"):
                w("           caption:")
                for ln in s["caption"]:
                    w(f"             {ln}")
            if s.get("note"):
                w(f"           note:    {s['note']}")
            w(f"           register: {register_line(s)}")
            w("")
    w("=" * 78)
    w("HELD (not in the 14 days)")
    for h in plan_held:
        w(f"  {h['slug']}: {h['why']}")
    w("")
    return "\r\n".join(L) + "\r\n"


def slate_block(days, counts):
    L = ["<!-- order:start (generated by postpack.py from plan-14d.json; edit the JSON and rerun, not this block) -->", "",
         "| Day | Date | Morning | Midday | Evening |", "|---|---|---|---|---|"]
    for k in sorted(days):
        d = days[k][0]["date"]
        cells = []
        for s in days[k]:
            what = s["slug"] if (s.get("src") and s.get("_copied")) else (f"MISSING: {s['slug']}" if s["lane"] != "founder" else f"MISSING, you film: {s['slug']}")
            where = " (personal IG)" if s["account"] == "kenneth" else ""
            cells.append(f"**{LANE_NAME[s['lane']].lower()}** {what} `{s['tag']}`{where}")
        L.append(f"| {k} | {DOW[d.weekday()]} {d.strftime('%m-%d')} | " + " | ".join(cells) + " |")
    L += ["", f"Finished files: **{counts['ready']} of 42**. MISSING: {counts['missing_founder']} founder (Kenneth films), "
          f"{counts['missing_d2c']} D2C, {counts['missing_meme']} meme.", "", "<!-- order:end -->"]
    return "\n".join(L)


plan_held = []


def main():
    global plan_held
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", default=PLAN)
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--slate", default=SLATE)
    ap.add_argument("--day1")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    plan = json.load(open(a.plan, encoding="utf-8-sig"))
    plan_held = plan.get("held", [])
    day1 = date.fromisoformat(a.day1 or plan["day1_default"])
    days = build(plan, day1, load_daily())
    counts = {"ready": 0, "missing": 0, "missing_founder": 0, "missing_d2c": 0, "missing_meme": 0}
    if not a.dry_run:
        os.makedirs(a.out, exist_ok=True)
    for k in sorted(days):
        for s in days[k]:
            name = dest_name(s)
            src = os.path.join(ROOT, s["src"]) if s.get("src") else None
            if src and not os.path.isfile(src):
                print(f"WARN day {k} {s['lane']}: source not on disk ({s['src']}); listed as MISSING")
                src = None
            if src:
                dst = os.path.join(a.out, name)
                same = os.path.isfile(dst) and os.path.getsize(dst) == os.path.getsize(src)
                if not a.dry_run and not same:
                    shutil.copy2(src, dst)  # copy, never move
                s["_copied"] = True
                counts["ready"] += 1
            else:
                counts["missing"] += 1
                counts["missing_" + s["lane"]] += 1
    text = readme(days, counts, day1)
    block = slate_block(days, counts)
    if a.dry_run:
        print(block)
    else:
        with open(os.path.join(a.out, "README.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        if os.path.isfile(a.slate):
            s = open(a.slate, encoding="utf-8").read()
            new, n = re.subn(r"<!-- order:start.*?<!-- order:end -->", lambda _: block, s, flags=re.S)
            if n == 1:
                with open(a.slate, "w", encoding="utf-8", newline="\n") as f:
                    f.write(new)
            else:
                print(f"WARN: slate has {n} order blocks (expected 1); slate not touched")
    print(f"day 1 = {day1}  ready {counts['ready']} / 42  missing {counts['missing']} "
          f"(founder {counts['missing_founder']}, d2c {counts['missing_d2c']}, meme {counts['missing_meme']})"
          + ("" if a.dry_run else f"  -> {a.out}"))


if __name__ == "__main__":
    main()
