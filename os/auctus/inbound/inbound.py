#!/usr/bin/env python3
"""TORQUE inbound learning layer -- Class C, deterministic, no model, no key.

Question it answers: which published asset (post, newsletter issue, site page,
talk, referral) actually makes a buyer come to Kenneth, and how fast.

Stores, one learner:
  os/auctus/inbound/inbound.jsonl   every inbound touch (a person who came to US)
  os/auctus/inbound/assets.jsonl    every asset Kenneth PUBLISHED, with its UTM id
  os/auctus/inbound/queue.jsonl     drafted-not-yet-posted assets (planned date, UTM,
                                    draft path). NOT posts: readers of assets.jsonl
                                    never need this file. `posted` moves a row across.
  areas/content/auctus/performance.jsonl   read-only: legacy post metrics (aston/posted)

Subcommands
  asset  --id ID --channel C --kind K --topic T --posted YYYY-MM-DD [--hook TEXT] [--url URL]
  queue  --id ID --channel C --kind K --topic T --planned D --cta call|issue|dm|other
         [--issue SLUG] [--hook TEXT] [--draft PATH]     stage a drafted post
  queued [--all]               list the queue, verify each draft carries its UTM,
                               print the one command to run after posting
  posted ID [--date D]         THE post-time step: registers a queued asset (date
                               defaults to today). Idempotent.
  log    --date D --channel C --firm NAME [--asset ID] [--how TEXT] [--qualified yes|no|unknown] [--call yes|no]
         [--held yes|no|unknown]
  update --firm NAME [--qualified ..] [--call ..] [--held yes|no] [--won ACV]
         --call = a call was BOOKED. --held = it actually happened (no = no-show).
         The 2026-10-07 free-call kill check reads both: no-show >30% after 10,
         or <2 of 10 held calls buying the Diagnostic (--won).
  learn  [--out PATH]          writes the report; prints the path
  check                        exit 1 if the capture layer is dark (nothing logged in 14d)

Rules baked in:
  - A number nobody logged is UNMEASURED, never 0.
  - A cell with n < MIN_N is reported as "insufficient", never ranked.
  - First-touch attribution only: the asset the person NAMED or the UTM they
    arrived on. If neither, asset = "unattributed" -- never guessed.
"""
from __future__ import annotations
import argparse, collections, datetime as dt, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
INBOUND = HERE / "inbound.jsonl"
ASSETS = HERE / "assets.jsonl"
QUEUE = HERE / "queue.jsonl"
BUILD = ROOT / "bin" / "newsletter" / "build.py"
sys.path.insert(0, str(ROOT / "bin" / "auctus"))
import booking  # noqa: E402  -- the ONE place the booking link + UTM shape live
LEGACY = ROOT / "areas" / "content" / "auctus" / "performance.jsonl"
DEALS = ROOT / "areas" / "auctus" / "lambo" / "deals.json"
REPORTS = HERE / "reports"
MIN_N = 5

CHANNELS = {"linkedin-personal", "linkedin-company", "instagram", "x", "newsletter",
            "site", "referral", "talk", "podcast", "search", "event", "other",
            # outbound sources of a booked call (C-Suite scoreboard, 2026-10-17)
            "outbound-phone", "outbound-email", "outbound-linkedin", "network"}
INBOUND_PREFIXES = ("inbound", "referral", "site", "newsletter", "content")


def today() -> str:
    return dt.date.today().isoformat()


def read_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def append(p: Path, row: dict) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def rewrite(p: Path, rows: list[dict]) -> None:
    tmp = p.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                   encoding="utf-8", newline="\n")
    os.replace(tmp, p)


# ---------------------------------------------------------------- features
NUM = re.compile(r"\$?\d[\d,\.]*%?")
TOPICS = {
    "real-estate": r"real estate|brokerage|realtor|agent|listing|title|closing|escrow|mortgage",
    "m&a/deals": r"m&a|deal flow|acquisition|deals",
    "ai-ops": r"\bai\b|automation|agent|workflow|llm|chatgpt",
    "ops-generic": r"bottleneck|system|process|operation|leverage|scale|efficien",
    "money-leak": r"invoice|revenue|leak|cost|\$|dispute|lost",
}


def hook_features(hook: str) -> dict:
    h = (hook or "").lower()
    topic = next((t for t, rx in TOPICS.items() if re.search(rx, h)), "other")
    return {
        "topic": topic,
        "has_number": bool(NUM.search(hook or "")),
        "opens_with_number": bool(re.match(r"\s*\$?\d", hook or "")),
        "abstract_open": bool(re.match(r"\s*(most|many|effort|what|opportunit|ai adoption|bottlenecks)", h)),
        "cta_reach_out": "reach out" in h or "feel free" in h,
    }


# ---------------------------------------------------------------- commands
def cmd_asset(a) -> None:
    prior = [r for r in read_jsonl(ASSETS) if r.get("id") == a.id]
    if prior:
        print(f"already registered: {a.id} (posted {prior[-1].get('posted')}); nothing written")
        return
    row = {"id": a.id, "channel": a.channel, "kind": a.kind, "topic": a.topic,
           "posted": a.posted, "hook": a.hook or "", "url": a.url or "",
           "utm": f"utm_source={a.channel}&utm_medium={a.kind}&utm_campaign={a.id}",
           "logged": today()}
    append(ASSETS, row)
    print(f"asset logged: {a.id}\n  link with ?{row['utm']}")


# ---------------------------------------------------------------- queue
def issues_in_build() -> dict:
    """slug -> send date, parsed from bin/newsletter/build.py ISSUES (approved issues only)."""
    if not BUILD.exists():
        return {}
    txt = BUILD.read_text(encoding="utf-8")
    return {m.group(2): m.group(3) for m in
            re.finditer(r'n=(\d+),\s*slug="([^"]+)",\s*date="(\d{4}-\d{2}-\d{2})"', txt)}


def queue_links(row: dict) -> dict:
    return booking.post_links(row["id"], row.get("issue") or None,
                              source=row["channel"], medium=row["kind"])


def verify_row(row: dict, built: dict) -> list[str]:
    """Deterministic checks. Empty list = ready to post and measurable."""
    probs = []
    L = queue_links(row)
    if row.get("issue"):
        d = built.get(row["issue"])
        if not d:
            probs.append(f"issue '{row['issue']}' is not in build.py ISSUES (not approved)")
        elif d > row["planned"]:
            probs.append(f"issue goes live {d}, after the planned post date {row['planned']}")
    dp = ROOT / row["draft"] if row.get("draft") else None
    if not dp or not dp.exists():
        probs.append(f"draft not found: {row.get('draft')}")
        return probs
    txt = dp.read_text(encoding="utf-8-sig")
    if row.get("issue") and L["issue"] not in txt:
        probs.append("draft's issue link is missing this asset's UTM")
    # A call CTA may point at Calendly directly OR at our own site carrying this
    # asset's UTM: the homepage copies utm_* onto its booking button (index.html
    # "Attribution" script), so the booking stays attributed. Kenneth 2026-10-18:
    # the IG bio links to the site, not to Calendly.
    utm = L["book"].split("?", 1)[1] if "?" in L["book"] else ""
    site_ok = bool(utm) and re.search(
        r"https://auctussystemsops\.com/[^\s)\"'<]*\?" + re.escape(utm), txt) is not None
    if row.get("cta") == "call" and L["book"] not in txt and not site_ok:
        probs.append("draft's booking link is missing, stale, or lacks this asset's UTM")
    for u in set(re.findall(r"https://calendly\.com/[^\s)\"'<]+", txt)):
        if not u.startswith(booking.BOOK_BASE + "?"):
            probs.append(f"draft carries a booking link that isn't booking.BOOK_BASE: {u.split('?')[0]}")
            break
    return probs


def posted_cmd(row_id: str) -> str:
    return f"python os/auctus/inbound/inbound.py posted {row_id}"


def cmd_queue(a) -> None:
    if a.channel not in CHANNELS:
        sys.exit(f"channel must be one of {sorted(CHANNELS)}")
    rows = read_jsonl(QUEUE)
    if any(r["id"] == a.id for r in rows):
        sys.exit(f"{a.id} is already queued")
    if any(r.get("id") == a.id for r in read_jsonl(ASSETS)):
        sys.exit(f"{a.id} is already a posted asset")
    row = {"id": a.id, "channel": a.channel, "kind": a.kind, "topic": a.topic,
           "planned": a.planned, "cta": a.cta, "issue": a.issue or "",
           "hook": a.hook or "", "draft": a.draft or "", "status": "queued",
           "queued": today()}
    row["utm"] = queue_links(row)["utm"]
    append(QUEUE, row)
    print(f"queued: {a.id} for {a.planned}\n  after posting: {posted_cmd(a.id)}")


def cmd_queued(a) -> None:
    built = issues_in_build()
    rows = sorted(read_jsonl(QUEUE), key=lambda r: (r["planned"], r["id"]))
    live = {r["id"] for r in read_jsonl(ASSETS)}
    bad = 0
    for r in rows:
        done = r["id"] in live
        if done and not a.all:
            continue
        probs = [] if done else verify_row(r, built)
        bad += bool(probs)
        flag = "POSTED" if done else ("OK" if not probs else "BLOCKED")
        print(f"{r['planned']}  {flag:7}  {r['id']}  (cta: {r['cta']})")
        for p in probs:
            print(f"           - {p}")
        if not done:
            print(f"           after posting: {posted_cmd(r['id'])}")
    if not rows:
        print("queue is empty")
    sys.exit(1 if bad else 0)


def cmd_posted(a) -> None:
    rows = read_jsonl(QUEUE)
    hit = [r for r in rows if r["id"] == a.id]
    if not hit:
        sys.exit(f"{a.id} is not in the queue. `queued` lists what is.")
    r = hit[-1]
    prior = [x for x in read_jsonl(ASSETS) if x.get("id") == a.id]
    if prior:
        print(f"already registered: {a.id} (posted {prior[-1].get('posted')}); nothing written")
        return
    date = a.date or today()
    probs = [p for p in verify_row(dict(r, planned=date), issues_in_build())
             if not p.startswith("draft")]   # the draft is history once it's posted
    if probs and not a.force:
        sys.exit("not registered:\n  - " + "\n  - ".join(probs) +
                 "\nIf it really went up, rerun with --force.")
    L = queue_links(r)
    row = {"id": r["id"], "channel": r["channel"], "kind": r["kind"], "topic": r["topic"],
           "posted": date, "hook": r.get("hook", ""), "url": L.get("issue") or L["book"],
           "utm": L["utm"], "logged": today(), "cta": r.get("cta", ""),
           "planned": r["planned"], "queued_from": "queue.jsonl"}
    append(ASSETS, row)
    r["status"], r["posted"] = "posted", date
    rewrite(QUEUE, rows)
    print(f"registered: {r['id']} posted {date}. Any booking or visit tagged "
          f"utm_campaign={r['id']} now joins to it.")


def cmd_log(a) -> None:
    if a.channel not in CHANNELS:
        sys.exit(f"channel must be one of {sorted(CHANNELS)}")
    known = {r.get("id") for r in read_jsonl(ASSETS)} | {r["id"] for r in read_jsonl(QUEUE)}
    if a.asset and a.asset != "unattributed" and a.asset not in known:
        print(f"warning: asset {a.asset!r} is not a known asset id (typo?). Logged as given.")
    row = {"date": a.date or today(), "channel": a.channel, "firm": a.firm,
           "asset": a.asset or "unattributed", "how": a.how or "",
           "qualified": a.qualified, "call": a.call, "held": a.held, "won_acv": None,
           "logged": today()}
    append(INBOUND, row)
    print(f"inbound logged: {a.firm} via {a.channel} / {row['asset']}")


def cmd_update(a) -> None:
    rows = read_jsonl(INBOUND)
    hit = [r for r in rows if r["firm"].lower() == a.firm.lower()]
    if not hit:
        sys.exit(f"no inbound row for {a.firm!r}")
    r = hit[-1]
    if a.qualified: r["qualified"] = a.qualified
    if a.call: r["call"] = a.call
    if a.held: r["held"] = a.held
    if a.won is not None: r["won_acv"] = a.won
    r["updated"] = today()
    rewrite(INBOUND, rows)
    print(f"updated {a.firm}")


def deal_sources() -> collections.Counter:
    if not DEALS.exists():
        return collections.Counter()
    d = json.loads(DEALS.read_text(encoding="utf-8-sig"))
    deals = d if isinstance(d, list) else d.get("deals", [])
    c = collections.Counter()
    for x in deals:
        s = (x.get("source") or "").lower()
        c["inbound" if s.startswith(INBOUND_PREFIXES) else "outbound"] += 1
    return c


def fmt(v) -> str:
    return "UNMEASURED" if v is None else str(v)


def cmd_learn(a) -> Path:
    legacy = read_jsonl(LEGACY)
    assets = read_jsonl(ASSETS)
    inbound = read_jsonl(INBOUND)
    src = deal_sources()
    L = []
    w = L.append
    w(f"# Inbound learning report -- {today()}\n")
    w("Class C. Deterministic. Cells with n < %d are reported, never ranked.\n" % MIN_N)

    # 1. Is anything coming in?
    w("## 1. Is anything coming in?\n")
    tot = sum(src.values())
    w(f"- Pipeline origin (deals.json): **{src['inbound']} inbound / {src['outbound']} outbound** of {tot}.")
    last30 = [r for r in inbound if r["date"] >= (dt.date.today() - dt.timedelta(days=30)).isoformat()]
    w(f"- Inbound touches logged: {len(inbound)} all-time, {len(last30)} in 30d.")
    calls = [r for r in inbound if r.get("call") == "yes"]
    qual = [r for r in inbound if r.get("qualified") == "yes"]
    w(f"- Inbound -> qualified: {len(qual)}; inbound -> call: {len(calls)}; won: "
      f"{sum(1 for r in inbound if r.get('won_acv'))}.")
    if not inbound:
        w("- **The capture layer is dark.** Nothing inbound has ever been logged, so every "
          "downstream number in this report is UNMEASURED, not zero.")
    # Show rate: the 2026-10-07 free-call kill check. A booked call with no
    # held/no-show logged is UNMEASURED, never counted as either.
    if calls:
        held = [r for r in calls if r.get("held") == "yes"]
        noshow = [r for r in calls if r.get("held") == "no"]
        resolved = len(held) + len(noshow)
        w(f"- Free calls booked: {len(calls)}; held {len(held)}, no-show {len(noshow)}, "
          f"not yet logged {len(calls) - resolved}.")
        if resolved >= 10:
            w(f"- No-show rate: **{len(noshow) / resolved:.0%}** of {resolved} resolved "
              f"(kill line: >30% after 10).")
        else:
            w(f"- No-show rate: insufficient ({resolved} resolved; the kill check reads it at 10).")
        w(f"- Held -> bought the Diagnostic: {sum(1 for r in held if r.get('won_acv'))} of "
          f"{len(held)} (kill line: <2 of 10 held).")
    w("")

    # 2. Publishing cadence
    w("## 2. Publishing cadence (the input)\n")
    posts = sorted([r for r in legacy if r.get("status") == "posted"], key=lambda r: r["posted"])
    allp = posts + [{"posted": r["posted"], "platform": r["channel"]} for r in assets]
    if allp:
        lastp = max(r["posted"] for r in allp)
        gap = (dt.date.today() - dt.date.fromisoformat(lastp)).days
        w(f"- Posts on record: {len(allp)} (legacy {len(posts)}, new-ledger {len(assets)}). "
          f"Last post: {lastp} (**{gap} days ago**).")
        byp = collections.Counter(r["platform"] for r in allp)
        w(f"- By channel: " + ", ".join(f"{k} {v}" for k, v in byp.most_common()))
        for ch in sorted(byp):
            lc = max(r["posted"] for r in allp if r["platform"] == ch)
            w(f"  - {ch}: last {lc} ({(dt.date.today() - dt.date.fromisoformat(lc)).days}d ago)")
        social = [r["posted"] for r in allp if r["platform"] != "newsletter"]
        if social:
            gap = (dt.date.today() - dt.date.fromisoformat(max(social))).days
            w(f"- **Last social post: {max(social)} ({gap} days ago).** A newsletter page on the "
              "site is not distribution; nobody sees it unless something points at it.")
        wk = collections.Counter(dt.date.fromisoformat(r["posted"]).isocalendar()[:2] for r in allp)
        w(f"- Active weeks: {len(wk)}; max posts in a week: {max(wk.values())}.")
    w("")

    # 3. What the existing corpus says
    w("## 3. What the existing corpus says\n")
    feats = []
    for r in posts:
        f = hook_features(r.get("hook", ""))
        f.update(platform=r["platform"], imp=r.get("impressions"), likes=r.get("likes"),
                 replies=r.get("replies"), calls=r.get("calls_booked"))
        feats.append(f)
    w("| platform | n | impressions (mean) | likes (mean) | replies | calls |")
    w("|---|---|---|---|---|---|")
    for p in sorted({f["platform"] for f in feats}):
        g = [f for f in feats if f["platform"] == p]
        imp = [f["imp"] for f in g if f["imp"] is not None]
        lk = [f["likes"] for f in g if f["likes"] is not None]
        rp = [f["replies"] for f in g if f["replies"] is not None]
        w(f"| {p} | {len(g)} | {round(sum(imp)/len(imp)) if imp else 'UNMEASURED'} "
          f"| {round(sum(lk)/len(lk),1) if lk else 'UNMEASURED'} | {sum(rp) if rp else 'UNMEASURED'} "
          f"| {'UNMEASURED' if all(f['calls'] is None for f in g) else sum(f['calls'] or 0 for f in g)} |")
    w("")
    w("Hook features across the corpus (counts):\n")
    for k in ("abstract_open", "has_number", "opens_with_number", "cta_reach_out"):
        n = sum(1 for f in feats if f[k])
        w(f"- {k}: {n}/{len(feats)}")
    tc = collections.Counter(f["topic"] for f in feats)
    w(f"- topics: " + ", ".join(f"{k} {v}" for k, v in tc.most_common()))
    w("")
    li = [f for f in feats if f["platform"] == "linkedin" and f["imp"] is not None]
    if len(li) < MIN_N:
        w(f"- LinkedIn impressions by feature: **insufficient** (n={len(li)} < {MIN_N}). "
          "Not ranked. Raw rows only:")
        for f in li:
            w(f"  - {f['imp']} imp, topic={f['topic']}, number={f['has_number']}, cta={f['cta_reach_out']}")
    w("")

    # 4. Asset -> inbound yield
    w("## 4. Asset -> inbound yield (the thing the layer exists to learn)\n")
    if not inbound:
        w("UNMEASURED. No inbound rows. The join below fills in on the first `log`.\n")
    else:
        by = collections.defaultdict(lambda: {"n": 0, "q": 0, "c": 0})
        for r in inbound:
            b = by[(r["channel"], r["asset"])]
            b["n"] += 1; b["q"] += r.get("qualified") == "yes"; b["c"] += r.get("call") == "yes"
        w("| channel | asset | inbound | qualified | calls | read |")
        w("|---|---|---|---|---|---|")
        for (ch, asst), b in sorted(by.items(), key=lambda kv: -kv[1]["c"]):
            w(f"| {ch} | {asst} | {b['n']} | {b['q']} | {b['c']} | "
              f"{'rankable' if b['n'] >= MIN_N else 'insufficient'} |")
        un = sum(1 for r in inbound if r["asset"] == "unattributed")
        w(f"\nUnattributed: {un}/{len(inbound)}. Above 30% means ask 'what made you reach out?' on every call.")
    w("")

    # 5. Queue: drafted posts, and any whose date passed with no `posted` run
    w("## 5. Post queue (drafted, not yet registered)\n")
    q = read_jsonl(QUEUE)
    live_ids = {r.get("id") for r in assets}
    pend = [r for r in q if r["id"] not in live_ids]
    over = [r for r in pend if r["planned"] < today()]
    w(f"- Queued: {len(q)}; registered as posted: {len(q) - len(pend)}; pending: {len(pend)}.")
    if over:
        w(f"- **{len(over)} past their planned date with no `posted` run.** Either they went up "
          "and weren't registered (run `inbound.py posted <id> --date <day>`), or they didn't go up. "
          "Not counted as posts either way:")
        for r in over:
            w(f"  - {r['planned']} {r['id']}")
    w("")

    # 6. Capture-layer gaps (deterministic)
    w("## 6. Capture gaps (what keeps this layer blind)\n")
    gaps = []
    if not inbound: gaps.append("No inbound has ever been logged (`inbound.py log`).")
    if not assets: gaps.append("No asset carries a UTM id yet (`inbound.py asset`), so site visits can't be tied to a post.")
    if allp and gap > 14: gaps.append(f"Nothing published in {gap} days; the input is zero.")
    if feats and all(f["calls"] is None for f in feats): gaps.append("calls_booked was never filled on any post.")
    past = [r for r in inbound if r.get("call") == "yes" and r["date"] < today()]
    if past and all(r.get("held", "unknown") == "unknown" for r in past):
        gaps.append("No booked call has a held/no-show logged (`inbound.py update --firm X --held yes|no`), "
                    "so the free-call kill check cannot be read.")
    for g in gaps:
        w(f"- {g}")
    if not gaps:
        w("- none")
    w("")

    REPORTS.mkdir(parents=True, exist_ok=True)
    out = Path(a.out) if getattr(a, "out", None) else REPORTS / f"{today()}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(out)
    return out


def cmd_check(a) -> None:
    rows = read_jsonl(INBOUND) + read_jsonl(ASSETS)
    cutoff = (dt.date.today() - dt.timedelta(days=14)).isoformat()
    recent = [r for r in rows if r.get("logged", "") >= cutoff]
    if not recent:
        print("DARK: nothing logged to the inbound layer in 14 days")
        sys.exit(1)
    print(f"OK: {len(recent)} rows in 14d")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("asset"); x.add_argument("--id", required=True); x.add_argument("--channel", required=True)
    x.add_argument("--kind", required=True); x.add_argument("--topic", required=True)
    x.add_argument("--posted", default=today()); x.add_argument("--hook"); x.add_argument("--url")
    x = s.add_parser("queue"); x.add_argument("--id", required=True); x.add_argument("--channel", required=True)
    x.add_argument("--kind", required=True); x.add_argument("--topic", required=True)
    x.add_argument("--planned", required=True); x.add_argument("--cta", required=True,
                                                               choices=["call", "issue", "dm", "other"])
    x.add_argument("--issue"); x.add_argument("--hook"); x.add_argument("--draft")
    x = s.add_parser("queued"); x.add_argument("--all", action="store_true")
    x = s.add_parser("posted"); x.add_argument("id"); x.add_argument("--date")
    x.add_argument("--force", action="store_true")
    x = s.add_parser("log"); x.add_argument("--date"); x.add_argument("--channel", required=True)
    x.add_argument("--firm", required=True); x.add_argument("--asset"); x.add_argument("--how")
    x.add_argument("--qualified", default="unknown", choices=["yes", "no", "unknown"])
    x.add_argument("--call", default="no", choices=["yes", "no"])
    x.add_argument("--held", default="unknown", choices=["yes", "no", "unknown"])
    x = s.add_parser("update"); x.add_argument("--firm", required=True)
    x.add_argument("--qualified", choices=["yes", "no", "unknown"]); x.add_argument("--call", choices=["yes", "no"])
    x.add_argument("--held", choices=["yes", "no"])
    x.add_argument("--won", type=float)
    x = s.add_parser("learn"); x.add_argument("--out")
    s.add_parser("check")
    a = p.parse_args()
    {"asset": cmd_asset, "queue": cmd_queue, "queued": cmd_queued, "posted": cmd_posted,
     "log": cmd_log, "update": cmd_update, "learn": cmd_learn, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    main()
