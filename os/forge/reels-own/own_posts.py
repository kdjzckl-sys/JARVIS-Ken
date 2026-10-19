"""Own-post reel scoring + reel -> lead attribution. Class C: deterministic, no model, no network. Idempotent.

Built by ANVIL (forge) for the two reels labs: os/auctus/reels-lab (TORQUE) and os/altego/startup-reels-lab (PRISM).
The labs own their FINDINGS; this module only hands them one rendered section (render_section) and never
writes inside a lab. Brief: inbox/routed/2026-10-19-reels-own-post-scoring.md.

Same rules as the labs (os/auctus/reels-lab/notes.md):
  ratio     = views / the account's own median over its 35 most recent posts that are >= 7 days old
  breakout  = ratio >= 2.0
  fresh     = posts under 7 days old are left out of the baseline AND of scoring (views still accruing)
  evidence  = n < 5 is not evidence; a cell is printed with `*` and the summary says so
Own rows are kept OUT of the competitor ledger on purpose: our posts are compared against the lab's base
rates, they are not mixed into its claims.

Inputs (all read-only here except the two sidecars this module owns the format of):
  /posted store    areas/content/<brand>/performance.jsonl      written only by bin/loops/log-post.ps1
  IG metrics       os/forge/reels-own/metrics/<brand>.jsonl      written only by `ingest` (from an MCP snapshot)
  attribution      areas/auctus/attribution/source_reel.jsonl    written only by `attribute` (TORQUE / lambo run it)

CLI (py -I -B os/forge/reels-own/own_posts.py ...):
  ingest    --brand B --from snapshot.json        upsert IG media + insights into the metrics sidecar
  attribute --keyword K --lead ID [--channel C] [--booked] [--call-date D] [--at D]
                                                  record that a lead arrived on a reel's keyword (sidecar, never deals.json)
  show      --brand B [--today D]                 print the own-post section exactly as a lab would render it
  selftest                                        fixture run in a temp dir: zeros, fresh exclusion, n<5, keyword join,
                                                  ambiguous keyword refused, test lead lands on its reel, idempotence
Env overrides (tests and dry runs): REELS_OWN_ROOT (repo root), REELS_OWN_METRICS (dir), REELS_OWN_ATTRIB (file).
"""
import json, os, re, sys, datetime, statistics as st
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BREAK, MIN_N, FRESH_DAYS, WINDOW, MIN_BASE = 2.0, 5, 7, 35, 3
REEL_PLATFORMS = ("instagram", "tiktok", "youtube")
BRANDS = ("auctus", "altego")
KW_RE = re.compile(r"(?:^|[^:\w/])//([A-Za-z0-9][A-Za-z0-9_-]*)")       # same as log-post.ps1 Get-CtaKeyword form 1
QUOTE = "[\"'‘’“”]"
KW_RE2 = re.compile(r"(?i)\b(?:reply|comment|dm|text)\s+" + QUOTE + r"([A-Za-z0-9][A-Za-z0-9_-]*)" + QUOTE)
LEAD_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,63}$")
CHANNELS = ("ig_dm", "ig_comment", "email", "linkedin", "call", "form", "other")


def root():
    return os.environ.get("REELS_OWN_ROOT") or os.path.abspath(os.path.join(HERE, "..", "..", ".."))
def store_path(brand): return os.path.join(root(), "areas", "content", brand, "performance.jsonl")
def metrics_path(brand): return os.path.join(os.environ.get("REELS_OWN_METRICS") or os.path.join(HERE, "metrics"), brand + ".jsonl")
def attrib_path(): return os.environ.get("REELS_OWN_ATTRIB") or os.path.join(root(), "areas", "auctus", "attribution", "source_reel.jsonl")

def num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None
def read_jsonl(p):
    if not os.path.exists(p): return []
    out = []
    for l in open(p, encoding="utf-8-sig"):
        l = l.strip()
        if not l: continue
        try: out.append(json.loads(l))
        except Exception: pass
    return out
def write_jsonl(p, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:   # BOM-less, LF
        for r in rows: f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    os.replace(tmp, p)

def keyword_of(text):
    """The CTA keyword in a caption, same order as log-post.ps1: `//word`, then reply/comment/dm/text "word". '' if none."""
    t = text or ""
    m = KW_RE.search(t) or KW_RE2.search(t)
    return m.group(1).lower() if m else ""

def day(s):
    """'2026-10-12', '20261012' or an IG timestamp '2026-10-12T14:03:00+0000' -> date, else None."""
    if not s: return None
    s = str(s)
    for fmt, n in (("%Y-%m-%d", 10), ("%Y%m%d", 8)):
        try: return datetime.datetime.strptime(s[:n], fmt).date()
        except ValueError: pass
    return None


# ---------------------------------------------------------------- ingest (IG snapshot -> metrics sidecar)
def ingest(brand, snap, fetched=None):
    """snap = {"account": "<ig username>", "fetched": "YYYY-MM-DD",
               "media": [instagram_list_media items], "insights": [instagram_media_insights results]}.
    Upsert by media id; a later fetch replaces the metrics of an earlier one. Rewrites the whole file sorted by
    (timestamp, id), so re-ingesting the same snapshot is a no-op byte for byte."""
    if brand not in BRANDS: raise SystemExit(f"--brand must be one of {BRANDS}")
    acct = (snap.get("account") or "").strip()
    if not acct: raise SystemExit("snapshot has no 'account' (the IG username from instagram_whoami); refusing to guess")
    fetched = fetched or snap.get("fetched")
    if not day(fetched): raise SystemExit("snapshot has no valid 'fetched' date (YYYY-MM-DD)")
    ins = {}
    for i in snap.get("insights") or []:
        if isinstance(i, dict) and i.get("media_id") and isinstance(i.get("metrics"), dict) and not i.get("error"):
            ins[str(i["media_id"])] = i["metrics"]
    have = {r["media_id"]: r for r in read_jsonl(metrics_path(brand))}
    added = updated = skipped = 0
    for m in snap.get("media") or []:
        mid = str(m.get("id") or "")
        if not mid: continue
        mx = ins.get(mid)
        if mx is None: skipped += 1; continue          # listed but no insights: unmeasured, never invent a zero
        row = {"media_id": mid, "account": acct, "platform": "instagram", "permalink": m.get("permalink"),
               "caption": m.get("caption"), "media_type": m.get("media_type"),
               "media_product_type": m.get("media_product_type"), "timestamp": m.get("timestamp"),
               "fetched": fetched, "cta_keyword": keyword_of(m.get("caption")),
               "views": num(mx.get("views")), "reach": num(mx.get("reach")), "likes": num(mx.get("likes")),
               "comments": num(mx.get("comments")), "shares": num(mx.get("shares")), "saved": num(mx.get("saved")),
               "total_interactions": num(mx.get("total_interactions")),
               "avg_watch_ms": num(mx.get("ig_reels_avg_watch_time"))}
        old = have.get(mid)
        if old and day(old.get("fetched")) and day(old["fetched"]) > day(fetched): skipped += 1; continue  # older snapshot never overwrites a newer one
        if old is None: added += 1
        elif old != row: updated += 1
        have[mid] = row
    rows = sorted(have.values(), key=lambda r: (r.get("timestamp") or "", r["media_id"]))
    write_jsonl(metrics_path(brand), rows)
    return {"added": added, "updated": updated, "skipped": skipped, "rows": len(rows), "path": metrics_path(brand)}


# ---------------------------------------------------------------- attribution sidecar (never deals.json)
def reels_by_keyword(brands=BRANDS):
    """keyword -> list of (brand, posted_id). Only reel platforms; a keyword on two posts is ambiguous."""
    out = defaultdict(list)
    for b in brands:
        for p in read_jsonl(store_path(b)):
            k = (p.get("cta_keyword") or "").strip().lower()
            if k and (p.get("platform") or "") in REEL_PLATFORMS: out[k].append((b, p.get("id")))
    return out

def attribute(keyword, lead, channel="other", booked=False, call_date=None, at=None):
    k = (keyword or "").strip().lstrip("/").lower()
    if not k: raise SystemExit("--keyword is required")
    if not LEAD_ID.match(lead or ""):
        raise SystemExit("--lead must be the pipeline id (1-64 chars of A-Z a-z 0-9 _ . : -), not a name or an email")
    if channel not in CHANNELS: raise SystemExit(f"--channel must be one of {CHANNELS}")
    hits = reels_by_keyword().get(k, [])
    if not hits: raise SystemExit(f"keyword '{k}' is on no registered reel (/posted). Nothing written.")
    if len(hits) > 1: raise SystemExit(f"keyword '{k}' is on {len(hits)} reels {hits}: a shared tag scores neither. Nothing written.")
    brand, rid = hits[0]
    at = at or datetime.date.today().isoformat()
    if not day(at): raise SystemExit("--at must be YYYY-MM-DD")
    if call_date and not day(call_date): raise SystemExit("--call-date must be YYYY-MM-DD")
    rows = read_jsonl(attrib_path())
    new = {"lead_id": lead, "keyword": k, "source_reel": rid, "brand": brand, "channel": channel, "at": at,
           "booked": bool(booked), "call_date": call_date}
    for i, r in enumerate(rows):
        if r.get("lead_id") == lead and r.get("source_reel") == rid:
            merged = dict(r); merged["booked"] = bool(r.get("booked")) or bool(booked)   # booked never un-books
            merged["call_date"] = call_date or r.get("call_date"); merged["channel"] = r.get("channel") or channel
            rows[i] = merged
            write_jsonl(attrib_path(), rows)
            return {"action": "updated", **merged}
    rows.append(new)
    write_jsonl(attrib_path(), rows)
    return {"action": "added", **new}

def leads_by_reel():
    agg = defaultdict(lambda: {"leads": 0, "booked": 0})
    for r in read_jsonl(attrib_path()):
        a = agg[r.get("source_reel")]; a["leads"] += 1; a["booked"] += 1 if r.get("booked") else 0
    return agg


# ---------------------------------------------------------------- own corpus (lab schema + own:true)
def load_own(brand, today=None):
    """Our posts in the lab corpus schema. Unit = one published post. IG media come from the metrics sidecar
    (all of them, registered or not, because the account median needs every post). /posted rows join on, in order:
    media_id, then url == permalink, then a CTA keyword unique on both sides. /posted rows on a reel platform that
    carry their own views and joined to nothing are kept too (TikTok / Shorts logged by hand). Nothing is invented:
    no views -> unmeasured -> not scored."""
    today = day(today) or datetime.date.today()
    posted = [p for p in read_jsonl(store_path(brand)) if (p.get("platform") or "") in REEL_PLATFORMS]
    by_mid = {str(p["media_id"]): p for p in posted if p.get("media_id")}
    by_url = {p["url"].rstrip("/"): p for p in posted if p.get("url")}
    kw_count = defaultdict(int)
    for p in posted:
        if p.get("cta_keyword"): kw_count[p["cta_keyword"].lower()] += 1
    media = read_jsonl(metrics_path(brand))
    mkw_count = defaultdict(int)
    for m in media:
        if m.get("cta_keyword"): mkw_count[m["cta_keyword"]] += 1
    by_kw = {p["cta_keyword"].lower(): p for p in posted if p.get("cta_keyword") and kw_count[p["cta_keyword"].lower()] == 1}
    media = [m for m in media if (m.get("media_product_type") or "REELS") == "REELS" or m.get("media_type") == "VIDEO"]
    rows, used, join = [], set(), {}
    for m in media:                                     # pass 1: strong keys
        p = by_mid.get(m["media_id"]) or by_url.get((m.get("permalink") or "").rstrip("/"))
        if p is None and m.get("cta_keyword") and mkw_count[m["cta_keyword"]] == 1: p = by_kw.get(m["cta_keyword"])
        if p is not None and p.get("id") not in used: join[m["media_id"]] = p; used.add(p.get("id"))
    # pass 2: same posting day, but ONLY when exactly one unmatched IG reel and one unmatched IG /posted row share it
    m_by_day, p_by_day = defaultdict(list), defaultdict(list)
    for m in media:
        if m["media_id"] not in join: m_by_day[day(m.get("timestamp"))].append(m)
    for p in posted:
        if p.get("id") not in used and p.get("platform") == "instagram": p_by_day[day(p.get("posted"))].append(p)
    for d0, ms in m_by_day.items():
        if d0 and len(ms) == 1 and len(p_by_day.get(d0, [])) == 1:
            join[ms[0]["media_id"]] = p_by_day[d0][0]; used.add(p_by_day[d0][0].get("id"))
    for m in media:
        p = join.get(m["media_id"])
        d = day(m.get("timestamp"))
        rows.append(_row(brand, m["account"], "instagram", m["media_id"], m.get("permalink"), d, today, m.get("caption"),
                         m.get("views"), m.get("likes"), m.get("comments"), m.get("shares"), m.get("saved"), m.get("reach"),
                         p, "instagram_media_insights " + str(m.get("fetched")), m.get("avg_watch_ms"), m.get("cta_keyword")))
    for p in posted:
        if p.get("id") in used: continue
        views = num(p.get("views")) or num(p.get("plays"))              # None -> counted as unmeasured, never scored
        rows.append(_row(brand, brand, p.get("platform"), p.get("id"), p.get("url"), day(p.get("posted")), today, p.get("hook"),
                         views, num(p.get("likes")), num(p.get("comments")), num(p.get("shares")), num(p.get("saves")),
                         num(p.get("reach")), p, "/posted store", None, p.get("cta_keyword")))
    return rows

def _row(brand, account, platform, rid, url, d, today, caption, views, likes, comments, shares, saved, reach, p, src, watch, kw):
    return {"account": f"{account}", "platform": platform, "account_type": "own", "audience": None, "category": f"own {brand} account",
            "followers": None, "id": rid, "url": url, "date": d.strftime("%Y%m%d") if d else None,
            "age_days": (today - d).days if d else None, "views": num(views), "likes": num(likes), "comments": num(comments),
            "repost_count": num(shares), "save_count": num(saved), "duration_s": None, "caption": caption,
            "founder_on_camera": None, "face_in_first_second": None, "hook_type": None, "hook_text": (p or {}).get("hook"),
            "format": None, "on_screen_text": None, "shows_product_ui": None,
            "cta": "comment_keyword" if (kw or (p or {}).get("cta_keyword")) else None,
            "screen_recording": None, "client_proof": None, "niche_callout": None,
            "metrics_source": src, "label_basis": "unlabelled (own post)", "own": True,
            "reach": num(reach), "avg_watch_ms": num(watch), "posted_id": (p or {}).get("id"),
            "cta_keyword": (kw or (p or {}).get("cta_keyword") or "").lower() or None, "via": (p or {}).get("via")}


def score_own(rows):
    """Per (account, platform): baseline = median views of the 35 most recent posts >= 7 days old. Fresh posts are
    returned unscored. Returns (scored, fresh, unmeasured, baselines)."""
    groups = defaultdict(list)
    fresh, unmeasured = [], []
    for r in rows:
        if num(r.get("views")) is None: unmeasured.append(r); continue
        if r.get("age_days") is None or r["age_days"] < FRESH_DAYS: fresh.append(r); continue
        groups[(r["account"], r["platform"])].append(r)
    scored, bases = [], {}
    for key, rs in groups.items():
        rs.sort(key=lambda r: (r.get("date") or "", str(r["id"])), reverse=True)
        win = rs[:WINDOW]
        bases[key] = {"n": len(win), "median": st.median(r["views"] for r in win) if win else None}
        if len(win) < MIN_BASE or not bases[key]["median"]: continue      # same floor as the labs' score()
        m = bases[key]["median"]
        for r in win:
            r = dict(r); v = r["views"] or None
            r["ratio"] = r["views"] / m
            r["save_rate"] = r["save_count"] / v if v and num(r.get("save_count")) is not None else None
            r["share_rate"] = r["repost_count"] / v if v and num(r.get("repost_count")) is not None else None
            scored.append(r)
    return scored, fresh, unmeasured, bases


# ---------------------------------------------------------------- the section a lab appends to FINDINGS.md
def _pct(x): return "-" if x is None else f"{x:.1%}"
def _med(v):
    v = [x for x in v if x is not None]
    return st.median(v) if v else None

def render_section(brand, base_rate=None, lab_save_rate=None, lab_share_rate=None, today=None, base_caveat=None):
    """Markdown for the lab's FINDINGS. Empty is fine: it prints zeros, never an invented number."""
    rows = load_own(brand, today)
    scored, fresh, unmeasured, bases = score_own(rows)
    leads = leads_by_reel()
    n = len(scored)
    br = sum(r["ratio"] >= BREAK for r in scored) / n if n else None
    tot_leads = sum(leads[r.get("posted_id")]["leads"] for r in scored + fresh if r.get("posted_id"))
    tot_booked = sum(leads[r.get("posted_id")]["booked"] for r in scored + fresh if r.get("posted_id"))
    o = [f"\n## Our own posts (own: true, brand `{brand}`)\n",
         "Built by `os/forge/reels-own/own_posts.py` (ANVIL); kept out of the competitor ledger above. "
         f"Ratio = views / our own median over our {WINDOW} most recent posts at least {FRESH_DAYS} days old; "
         f"breakout = >= {BREAK}x; posts under {FRESH_DAYS} days are listed, not scored. "
         "Metrics: Instagram insights snapshots (`os/forge/reels-own/metrics/`) or the /posted row; leads: "
         + ("`areas/auctus/attribution/source_reel.jsonl` (keyword -> reel).\n" if brand == "auctus" else
            "keyword -> reel where a lead names one; beta sign-ups attribute by the `?via=` tag (os/altego/attribution), not here.\n"),
         f"Own posts scored: {n} · fresh (unscored): {len(fresh)} · registered but unmeasured: {len(unmeasured)} · "
         f"own breakout share: {'-' if br is None else f'{br:.0%}'} vs lab base rate "
         f"{'-' if base_rate is None else f'{base_rate:.0%}'}{f' ({base_caveat})' if base_caveat else ''}"
         f"{'' if n >= MIN_N else f' · n={n} < {MIN_N}: not evidence'} · "
         f"leads on a reel keyword: {tot_leads} · booked calls: {tot_booked}\n"]
    if lab_save_rate is not None or lab_share_rate is not None:
        o.append(f"Median save rate: own {_pct(_med([r.get('save_rate') for r in scored]))} vs lab {_pct(lab_save_rate)} · "
                 f"median share rate: own {_pct(_med([r.get('share_rate') for r in scored]))} vs lab {_pct(lab_share_rate)}\n")
    for (acct, plat), b in sorted(bases.items()):
        o.append(f"- baseline `{acct}` on {plat}: median {b['median']:.0f} views over {b['n']} posts"
                 f"{'' if b['n'] >= MIN_BASE else f' (fewer than {MIN_BASE}: no ratios yet)'}")
    if scored or fresh:
        o.append("\n| date | post | platform | views | reach | ratio | save rate | share rate | keyword | leads | booked |\n|---|---|---|---|---|---|---|---|---|---|---|")
        for r in sorted(scored, key=lambda r: -r["ratio"]) + sorted(fresh, key=lambda r: r.get("date") or ""):
            L = leads[r.get("posted_id")] if r.get("posted_id") else {"leads": 0, "booked": 0}
            ratio = f"{r['ratio']:.2f}x{' **breakout**' if r['ratio'] >= BREAK else ''}" if "ratio" in r else f"fresh ({r.get('age_days')}d)"
            label = r.get("posted_id") or r["id"]
            o.append(f"| {r.get('date') or '-'} | {label} | {r['platform']} | {r['views']} | {r.get('reach') if r.get('reach') is not None else '-'} | "
                     f"{ratio} | {_pct(r.get('save_rate'))} | {_pct(r.get('share_rate'))} | {r.get('cta_keyword') or '-'} | {L['leads']} | {L['booked']} |")
    else:
        o.append("\nNo own post has metrics yet. Nothing is shown rather than a guessed number.")
    return "\n".join(o) + "\n"


# ---------------------------------------------------------------- selftest (temp dir, never touches the real stores)
def selftest():
    import tempfile
    fails = []
    def check(name, cond):
        print(("PASS " if cond else "FAIL ") + name)
        if not cond: fails.append(name)
    with tempfile.TemporaryDirectory() as t:
        os.environ["REELS_OWN_ROOT"] = t
        os.environ["REELS_OWN_METRICS"] = os.path.join(t, "metrics")
        os.environ["REELS_OWN_ATTRIB"] = os.path.join(t, "attrib", "source_reel.jsonl")
        today = "2026-10-30"
        s0 = render_section("auctus", base_rate=0.19, today=today)
        check("empty store renders zeros", "Own posts scored: 0" in s0 and "leads on a reel keyword: 0" in s0 and "No own post has metrics yet" in s0)
        st_p = store_path("auctus"); os.makedirs(os.path.dirname(st_p))
        posted = [{"id": f"2026-10-0{i}-kw{i}", "posted": f"2026-10-0{i}", "platform": "instagram", "cta_keyword": f"kw{i}", "hook": f"hook {i}"} for i in range(1, 7)]
        posted.append({"id": "2026-10-28-fresh", "posted": "2026-10-28", "platform": "instagram", "cta_keyword": "fresh", "hook": "fresh one"})
        posted.append({"id": "2026-09-01-li", "posted": "2026-09-01", "platform": "linkedin", "cta_keyword": "kw1", "hook": "linkedin dup kw"})
        write_jsonl(st_p, posted)
        media = [{"id": f"m{i}", "caption": f"Hook {i}. Comment //kw{i} and I'll send it", "media_type": "VIDEO", "media_product_type": "REELS",
                  "permalink": f"https://www.instagram.com/reel/m{i}/", "timestamp": f"2026-10-0{i}T15:00:00+0000"} for i in range(1, 7)]
        media.append({"id": "m7", "caption": "fresh //fresh", "media_type": "VIDEO", "media_product_type": "REELS", "permalink": "https://www.instagram.com/reel/m7/", "timestamp": "2026-10-28T15:00:00+0000"})
        media.append({"id": "m8", "caption": "no insights for me", "media_type": "VIDEO", "media_product_type": "REELS", "permalink": "x", "timestamp": "2026-10-02T15:00:00+0000"})
        views = {"m1": 100, "m2": 200, "m3": 300, "m4": 400, "m5": 500, "m6": 2000, "m7": 50}
        snap = {"account": "fixture_acct", "fetched": "2026-10-30", "media": media,
                "insights": [{"media_id": k, "metrics": {"views": v, "reach": v - 10, "saved": v // 50, "shares": v // 100}} for k, v in views.items()]}
        r1 = ingest("auctus", snap)
        b1 = open(metrics_path("auctus"), "rb").read()
        r2 = ingest("auctus", snap)
        check("ingest: 7 measured added, 1 listed-without-insights skipped", r1["added"] == 7 and r1["skipped"] == 1)
        check("ingest is idempotent byte for byte", r2["added"] == 0 and r2["updated"] == 0 and open(metrics_path("auctus"), "rb").read() == b1)
        old = dict(snap, fetched="2026-10-20", insights=[{"media_id": "m6", "metrics": {"views": 1}}])
        ingest("auctus", old)
        check("an older snapshot never overwrites a newer one", open(metrics_path("auctus"), "rb").read() == b1)
        rows = load_own("auctus", today)
        scored, fresh, unm, bases = score_own(rows)
        check("fresh post (<7d) excluded from baseline and scoring", len(fresh) == 1 and fresh[0]["id"] == "m7" and all(r["id"] != "m7" for r in scored))
        check("baseline = median of the 6 eligible posts (350)", bases[("fixture_acct", "instagram")]["median"] == 350)
        m6 = [r for r in scored if r["id"] == "m6"][0]
        check("2000 views / 350 = 5.71x breakout, joined to its /posted row by keyword", abs(m6["ratio"] - 2000 / 350) < 1e-9 and m6["posted_id"] == "2026-10-06-kw6")
        check("keyword shared with a LinkedIn post still joins (reel platforms only)", [r for r in scored if r["id"] == "m1"][0]["posted_id"] == "2026-10-01-kw1")
        res = attribute("kw6", "deal-0001", channel="ig_dm", at="2026-10-29")
        res2 = attribute("//KW6", "deal-0001", channel="ig_dm", booked=True, call_date="2026-11-02", at="2026-10-29")
        check("test lead on a keyword lands on its reel; re-run updates, never duplicates",
              res["source_reel"] == "2026-10-06-kw6" and res2["action"] == "updated" and len(read_jsonl(attrib_path())) == 1)
        for bad, why in (("nokw", "unknown keyword"), ("kw6", "email as lead id")):
            try:
                attribute(bad, "x@y.com" if why == "email as lead id" else "deal-0002"); check(f"refuses {why}", False)
            except SystemExit: check(f"refuses {why}", True)
        posted.append({"id": "2026-10-07-dup", "posted": "2026-10-07", "platform": "tiktok", "cta_keyword": "kw5", "hook": "dup"})
        write_jsonl(st_p, posted)
        try: attribute("kw5", "deal-0003"); check("refuses a keyword shared by two reels", False)
        except SystemExit: check("refuses a keyword shared by two reels", True)
        s1 = render_section("auctus", base_rate=0.19, lab_save_rate=0.009, today=today)
        check("section shows the lead and booked call against the reel",
              "| 2026-10-06-kw6 | instagram | 2000 |" in s1 and "| kw6 | 1 | 1 |" in s1 and "booked calls: 1" in s1)
        check("section is deterministic", s1 == render_section("auctus", base_rate=0.19, lab_save_rate=0.009, today=today))
        check("n=6 >= 5 is not flagged as not-evidence", "not evidence" not in s1.split("\n")[3])
    print(f"\n{'OK' if not fails else 'FAILED'}: {len(fails)} failure(s)")
    return 1 if fails else 0


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(prog="own_posts.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("ingest"); a.add_argument("--brand", required=True); a.add_argument("--from", dest="src", required=True)
    b = sub.add_parser("attribute"); b.add_argument("--keyword", required=True); b.add_argument("--lead", required=True)
    b.add_argument("--channel", default="other"); b.add_argument("--booked", action="store_true")
    b.add_argument("--call-date"); b.add_argument("--at")
    c = sub.add_parser("show"); c.add_argument("--brand", required=True); c.add_argument("--today")
    sub.add_parser("selftest")
    x = ap.parse_args(argv)
    if x.cmd == "selftest": return selftest()
    if x.cmd == "ingest":
        print(json.dumps(ingest(x.brand, json.load(open(x.src, encoding="utf-8-sig"))))); return 0
    if x.cmd == "attribute":
        print(json.dumps(attribute(x.keyword, x.lead, x.channel, x.booked, x.call_date, x.at))); return 0
    if x.cmd == "show":
        if x.brand not in BRANDS: raise SystemExit(f"--brand must be one of {BRANDS}")
        sys.stdout.write(render_section(x.brand, today=x.today)); return 0

if __name__ == "__main__":
    try: sys.stdout.reconfigure(encoding="utf-8")
    except Exception: pass
    sys.exit(main(sys.argv[1:]))
