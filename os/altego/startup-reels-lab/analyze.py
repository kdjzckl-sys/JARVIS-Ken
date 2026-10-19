"""Startup-reels learning layer v2. Class C: deterministic, no model, no network. Idempotent.

Run: python -I os/altego/startup-reels-lab/analyze.py
Reads : corpus.jsonl (external accounts) + our own posts (account `altego`, see load_altego)
Writes: FINDINGS.md (tables), hypotheses.json (machine ledger), hypotheses.md (rendered ledger)

Metric = OUTLIER RATIO = views / the account's own median over its last ~35 listed posts
(`account_median_views_listed`), falling back to the in-corpus median only when absent.
Next to reach we report like rate and SHARE RATE (repost_count / views, where the platform exposes it).
A cell with n < 5 is not evidence. Nothing here is causal.

Ledger rules (see hypotheses.md header): status is computed, never hand-set.
  open     n < 5, or < 3 accounts, or the bootstrap can't separate the cell from the rest
  holding  n >= 5, >= 3 accounts, bootstrap P(direction) >= 0.90
  killed   n >= 5, >= 3 accounts, bootstrap P(direction) <= 0.10 (data points the other way)
Our own posts outrank the external corpus: once account `altego` has >= 20 scored posts, any claim whose
altego cell has n >= 5 is judged on altego rows only; the external result is kept as `prior`.
"""
import json, os, re, sys, random, datetime, statistics as st
from collections import defaultdict
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
STORE = os.path.join(ROOT, "areas", "content", "altego", "performance.jsonl")   # /posted ground-truth store (read-only here)
ALABELS = os.path.join(HERE, "altego-labels.json")                              # our own hand labels, keyed by post id
BREAK, MIN_N, ALTEGO_MIN = 2.0, 5, 20
TODAY = datetime.date.today().isoformat()

def num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None

def load_external():
    p = os.path.join(HERE, os.environ.get("LAB_CORPUS", "corpus.jsonl"))
    return [json.loads(l) for l in open(p, encoding="utf8") if l.strip()] if os.path.exists(p) else []

def _own_engine():
    """ANVIL's own-post engine (os/forge/reels-own/own_posts.py), or None if it is absent."""
    import importlib.util
    p = os.environ.get("REELS_OWN_MODULE") or os.path.join(HERE, "..", "..", "forge", "reels-own", "own_posts.py")
    if not os.path.exists(p): return None
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("own_posts", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

LABEL_KEYS = ["founder_on_camera", "face_in_first_second", "hook_type", "hook_text", "format",
              "on_screen_text", "shows_product_ui", "cta", "trend_audio"]

def scored_altego():
    """Our posts, scored by the SAME rule the FINDINGS own-post section uses (PRISM 2026-10-19): the engine's
    load_own + score_own (IG insights sidecar or /posted row; baseline = median of our 35 most recent posts >= 7 days
    old; fresh posts unscored), then hand labels from altego-labels.json keyed by the /posted id. Falls back to the
    legacy whole-set-median path only if the engine is missing, and says so."""
    eng = _own_engine()
    if eng is None:
        print("WARN: os/forge/reels-own/own_posts.py missing; own posts scored on the legacy whole-set median", file=sys.stderr)
        return score(load_altego())
    labels = json.load(open(ALABELS, encoding="utf8")) if os.path.exists(ALABELS) else {}
    posted = {}
    if os.path.exists(STORE):
        for l in open(STORE, encoding="utf-8-sig"):
            try: p = json.loads(l) if l.strip() else None
            except Exception: p = None
            if p and p.get("id"): posted[p["id"]] = p
    scored, _fresh, _unmeasured, _bases = eng.score_own(eng.load_own("altego"))
    out = []
    for r in scored:
        pid = r.get("posted_id") or r.get("id")
        L, p = labels.get(pid, {}), posted.get(pid, {})
        r.update({k: L.get(k) if L.get(k) is not None else r.get(k) for k in LABEL_KEYS})
        r["account"], r["account_type"], r["id"] = "altego", "founder_led_brand", pid
        r["duration_s"] = num(p.get("duration_s")) or L.get("duration_s")
        r["like_rate"] = r["likes"] / r["views"] if num(r.get("likes")) is not None and r["views"] else None
        out.append(derive(r))
    return out

def load_altego():
    """LEGACY fallback only (scored_altego is the live path). Our posts. Metrics come from the /posted store row (views|impressions, likes, comments, shares, saves,
    duration_s) and labels from altego-labels.json. A row with no views is unmeasured and skipped. Nothing is invented."""
    rows = []
    if not os.path.exists(STORE): return rows
    labels = json.load(open(ALABELS, encoding="utf8")) if os.path.exists(ALABELS) else {}
    for l in open(STORE, encoding="utf-8-sig"):
        l = l.strip()
        if not l: continue
        try: p = json.loads(l)
        except Exception: continue
        views = num(p.get("views")) or num(p.get("impressions"))
        if not views: continue
        L = labels.get(p.get("id"), {})
        rows.append({"account": "altego", "platform": p.get("platform"), "account_type": "founder_led_brand",
                     "id": p.get("id"), "views": views, "likes": num(p.get("likes")), "comments": num(p.get("comments")),
                     "repost_count": num(p.get("shares")) or num(p.get("repost_count")), "duration_s": num(p.get("duration_s")) or L.get("duration_s"),
                     "caption": p.get("hook"), "date": p.get("posted"), "own": True,
                     **{k: L.get(k) for k in ["founder_on_camera", "face_in_first_second", "hook_type", "hook_text", "format",
                                              "on_screen_text", "shows_product_ui", "cta", "trend_audio"]}})
    return rows

EP = re.compile(r"\b(ep(isode)?\.?\s*\d+|day\s*\d+|part\s*\d+|week\s*\d+|#\d+\b)", re.I)
def dur_bucket(d):
    if not num(d): return None
    return "<=15s" if d <= 15 else "16-30s" if d <= 30 else "31-60s" if d <= 60 else ">60s"
def derive(r):
    r["duration"] = dur_bucket(r.get("duration_s"))
    t = f"{r.get('caption') or ''} {r.get('hook_text') or ''}"
    r["episodic"] = bool(EP.search(t))
    # confound control: person-led accounts (a face is the brand) vs product/brand accounts (the face is optional)
    person = r.get("account_type") in ("founder_personal", "founder_creator")
    for name, key in (("face", "face_in_first_second"), ("dur", "duration"), ("hook", "hook_type")):
        r[("person_" if person else "brand_") + name] = r.get(key)
        r[("brand_" if person else "person_") + name] = None
    # founder-led question, split by whose account it is (only rows where on-camera is known)
    fo = r.get("founder_on_camera")
    r["personal_on_cam"] = fo if r.get("account_type") == "founder_personal" and fo is not None else None
    r["creator_on_cam"] = fo if r.get("account_type") == "founder_creator" and fo is not None else None
    return r

def score(rows):
    by = defaultdict(list)
    for r in rows:
        if num(r.get("views")) and r["views"] > 0: by[r["account"]].append(r)
    out = []
    for a, rs in by.items():
        if len(rs) < 3: continue
        med = rs[0].get("account_median_views_listed") or st.median(r["views"] for r in rs)
        for r in rs:
            r["ratio"] = r["views"] / med if med else None
            r["like_rate"] = r["likes"] / r["views"] if num(r.get("likes")) is not None else None
            r["share_rate"] = r["repost_count"] / r["views"] if num(r.get("repost_count")) is not None else None
            if r["ratio"] is not None: out.append(derive(r))
    return out

def med(v):
    v = [x for x in v if x is not None]
    return st.median(v) if v else None
def pct(x): return "-" if x is None else f"{x:.1%}"
def sh(rs): return sum(x["ratio"] >= BREAK for x in rs) / len(rs) if rs else None

def boot(a, b, sign, B=2000, seed=20261007):
    """P(direction): share of bootstrap resamples where median ratio of a vs b points the claimed way."""
    if not a or not b: return None
    rng = random.Random(seed); ra = [x["ratio"] for x in a]; rb = [x["ratio"] for x in b]; hit = 0
    for _ in range(B):
        ma = st.median(rng.choices(ra, k=len(ra))); mb = st.median(rng.choices(rb, k=len(rb)))
        hit += (ma > mb) if sign > 0 else (ma < mb)
    return hit / B

# ---- the claims. id, feature, value, sign (+ = cell beats the rest, - = cell lags the rest), text ----
CLAIMS = [
 ("H01", "hook_type", "identity", +1, "Identity hooks ('you are X', 'how it feels to be X') beat the account's normal"),
 ("H02", "hook_type", "pov", +1, "POV hooks beat the account's normal"),
 ("H03", "hook_type", "question", -1, "Question hooks do not beat the account's normal"),
 ("H04", "duration", "<=15s", +1, "15 seconds or under beats longer cuts"),
 ("H05", "face_in_first_second", False, +1, "A faceless cover beats a face on the cover"),
 ("H05b", "brand_face", False, +1, "Within product/brand accounts, a faceless cover beats a face on the cover"),
 ("H05c", "person_face", True, +1, "Within person-led accounts (founders / creators), a face on the cover beats no face"),
 ("H04b", "brand_dur", "<=15s", +1, "Within product/brand accounts, 15s or under beats longer cuts"),
 ("H04c", "person_dur", "<=15s", +1, "Within person-led accounts, 15s or under beats longer cuts"),
 ("H01b", "brand_hook", "identity", +1, "Within product/brand accounts, identity hooks beat the rest"),
 ("H01c", "person_hook", "identity", +1, "Within person-led accounts, identity hooks beat the rest"),
 ("H18", "hook_type", "contrarian", -1, "Contrarian hooks ('stop being X', 'never say this') lag on reach"),
 ("H19", "hook_type", "secret", +1, "Secret / insider hooks ('the secret to', 'fast it feels illegal') beat the account's normal"),
 ("H20", "hook_type", "list", +1, "List hooks (numbered / 'things you can do') beat the account's normal"),
 ("H06", "shows_product_ui", True, -1, "Showing the product UI lags posts without it"),
 ("H07", "format", "interview_street", -1, "Street interviews lag other formats"),
 ("H08", "format", "talking_head", -1, "Talking heads lag other formats on reach"),
 ("H09", "format", "faceless_broll", +1, "Faceless atmosphere B-roll beats other formats"),
 ("H10", "on_screen_text", True, +1, "An on-screen text overlay beats none"),
 ("H11", "cta", "none", +1, "No CTA beats any CTA on reach posts"),
 ("H12", "founder_on_camera", True, -1, "Founder on camera lags on cold reach (founder content is for trust, not reach)"),
 ("H13", "episodic", True, +1, "Numbered / episodic posts (Ep 3, Day 12) beat one-offs"),
 ("H14", "trend_audio", True, -1, "Borrowed / trending audio lags original sound"),
 ("H15", "account_type", "founder_personal", +1, "Founder-personal accounts out-run their own norm more often than the other account types"),
 ("H16", "personal_on_cam", True, +1, "On a founder-personal account, the founder on camera beats the same account's off-camera posts"),
 ("H17", "creator_on_cam", True, +1, "On a founder-creator account, the founder on camera beats posts where a guest or no face is on screen"),
]
# Share-rate claims are judged on share_rate, not reach ratio, because for an identity product the send is the unit.
SHARE_CLAIMS = [
 ("S01", "hook_type", "identity", +1, "Identity hooks earn a higher share rate (repost_count / views)"),
 ("S03", "hook_type", "secret", +1, "Secret hooks earn a higher share rate"),
 ("S04", "hook_type", "contrarian", +1, "Contrarian hooks earn a higher share rate despite lower reach (shared to argue, not to reach)"),
 ("S02", "founder_on_camera", True, -1, "Founder-on-camera posts earn a lower share rate than the rest"),
]

def matches(r, f, v):
    x = r.get(f)
    return x is not None and x == v

def evaluate(rows, f, v, sign, metric="ratio"):
    cell = [r for r in rows if matches(r, f, v) and r.get(metric) is not None]
    rest = [r for r in rows if r.get(f) is not None and not matches(r, f, v) and r.get(metric) is not None]
    n, nacc = len(cell), len({r["account"] for r in cell})
    res = {"n": n, "n_accounts": nacc, "n_rest": len(rest)}
    if not cell or not rest: return {**res, "effect": None, "P": None, "status": "open", "why": "no data"}
    mc, mr = med([r[metric] for r in cell]), med([r[metric] for r in rest])
    if metric == "ratio":
        eff = {"cell_median_ratio": round(mc, 2), "rest_median_ratio": round(mr, 2),
               "cell_breakout": round(sh(cell), 2), "rest_breakout": round(sh(rest), 2)}
        P = boot(cell, rest, sign)
    else:
        eff = {"cell_median_share_rate": round(mc, 4), "rest_median_share_rate": round(mr, 4)}
        rc = [dict(ratio=r[metric], account=r["account"]) for r in cell]; rr = [dict(ratio=r[metric], account=r["account"]) for r in rest]
        P = boot(rc, rr, sign)
    if n < MIN_N: status, why = "open", f"n={n} < {MIN_N}: not evidence"
    elif nacc < 3: status, why = "open", f"only {nacc} accounts: one account is an anecdote"
    elif P >= 0.90: status, why = "holding", f"P(direction)={P:.2f}"
    elif P <= 0.10: status, why = "killed", f"P(direction)={P:.2f}: data points the other way"
    else: status, why = "open", f"P(direction)={P:.2f}: can't separate"
    conf = "none" if status == "open" and n < MIN_N else ("high" if P >= .97 or P <= .03 else "medium" if P >= .90 or P <= .10 else "low")
    return {**res, "effect": eff, "P": round(P, 3), "confidence": conf, "status": status, "why": why}

def build_ledger(ext, own):
    own_active = len(own) >= ALTEGO_MIN
    prev_path = os.path.join(HERE, "hypotheses.json")
    prev = {h["id"]: h for h in json.load(open(prev_path, encoding="utf8"))["claims"]} if os.path.exists(prev_path) else {}
    claims = []
    for table, metric in ((CLAIMS, "ratio"), (SHARE_CLAIMS, "share_rate")):
        for cid, f, v, sign, text in table:
            e = evaluate(ext, f, v, sign, metric)
            c = {"id": cid, "claim": text, "feature": f, "value": v, "direction": "beats" if sign > 0 else "lags", "metric": metric,
                 "source": "external", **e, "prior": None}
            if own_active:
                o = evaluate(own, f, v, sign, metric)
                if o["n"] >= MIN_N:
                    c["prior"] = {k: e[k] for k in ("n", "n_accounts", "effect", "P", "status")}
                    c.update({k: o[k] for k in o}); c["source"] = "altego"
            old = prev.get(cid)
            sig = (c["status"], c["n"], c["source"])
            if old and (old["status"], old["n"], old["source"]) == sig:
                c["first_seen"], c["status_since"], c["history"] = old["first_seen"], old["status_since"], old["history"]
            else:
                c["first_seen"] = old["first_seen"] if old else TODAY
                c["status_since"] = TODAY if not old or old["status"] != c["status"] else old["status_since"]
                c["history"] = (old["history"] if old else []) + [{"date": TODAY, "status": c["status"], "n": c["n"], "source": c["source"], "P": c.get("P")}]
            claims.append(c)
    return {"generated_by": "analyze.py", "external_rows_scored": len(ext), "altego_rows_scored": len(own),
            "altego_outranks_external": own_active, "claims": claims}

def render_ledger(L):
    o = ["# Hypothesis ledger (startup-reels lab)", "",
         "Generated by `analyze.py`; do not hand-edit (it is overwritten). Machine copy: `hypotheses.json` (carries full per-claim history).",
         f"External rows scored: {L['external_rows_scored']} · altego rows scored: {L['altego_rows_scored']} · "
         f"altego outranks external: {'YES (>=20 scored own posts)' if L['altego_outranks_external'] else f'no (needs {ALTEGO_MIN} scored own posts; Kenneth posts by hand, then /posted)'}", "",
         "Status: **holding** = n>=5, >=3 accounts, bootstrap P(direction)>=0.90 · **killed** = same, P<=0.10 · **open** = anything else. n<5 is not evidence.", "",
         "| id | claim | source | n (accts) | effect | P | conf | status | since |", "|---|---|---|---|---|---|---|---|---|"]
    for c in L["claims"]:
        e = c.get("effect") or {}
        if c["metric"] == "ratio" and e: eff = f"{e['cell_median_ratio']}x vs {e['rest_median_ratio']}x · breakout {e['cell_breakout']:.0%} vs {e['rest_breakout']:.0%}"
        elif e: eff = f"{e['cell_median_share_rate']:.2%} vs {e['rest_median_share_rate']:.2%} share rate"
        else: eff = "-"
        o.append(f"| {c['id']} | {c['claim']} | {c['source']} | {c['n']} ({c['n_accounts']}) | {eff} | {c.get('P','-')} | {c.get('confidence','-')} | **{c['status']}**{' (not evidence)' if c['n'] < MIN_N else ''} | {c['status_since']} |")
    o += ["", "## Status changes", ""]
    for c in L["claims"]:
        if len(c["history"]) > 1:
            o.append(f"- {c['id']}: " + " -> ".join(f"{h['status']} (n={h['n']}, {h['date']})" for h in c["history"]))
    return "\n".join(o) + "\n"

def main():
    ext_all = load_external()
    ext, own = score(ext_all), scored_altego()
    base = sum(r["ratio"] >= BREAK for r in ext) / len(ext) if ext else 0
    out = [f"# Startup reels: what beats an account's own median\n",
           f"Rows {len(ext_all)} · scored {len(ext)} across {len({r['account'] for r in ext})} accounts · breakout = >= {BREAK}x own median (last ~35 posts) · base breakout rate {base:.0%} · "
           f"share rate available on {sum(r.get('share_rate') is not None for r in ext)} rows · our own scored posts: {len(own)}\n",
           "Cells with n<5 are marked `*` and are not evidence. Share rate = repost_count / views (TikTok only; null elsewhere and on pre-v2 rows).\n"]
    def table(name, keyf, rows):
        g = defaultdict(list)
        for r in rows:
            k = keyf(r)
            if k is not None: g[str(k)].append(r)
        if not g: return
        out.append(f"\n## {name}\n\n| value | n | accts | median ratio | breakout share | lift | like rate | share rate |\n|---|---|---|---|---|---|---|---|")
        for k, rs in sorted(g.items(), key=lambda kv: -med([x["ratio"] for x in kv[1]])):
            s = sh(rs)
            out.append(f"| {k}{'*' if len(rs) < MIN_N else ''} | {len(rs)} | {len({x['account'] for x in rs})} | {med([x['ratio'] for x in rs]):.2f}x | {s:.0%} | {s/base if base else 0:.2f} | "
                       f"{pct(med([x['like_rate'] for x in rs]))} | {pct(med([x['share_rate'] for x in rs]))} |")
    for f in ["account_type", "founder_on_camera", "personal_on_cam", "creator_on_cam", "face_in_first_second", "hook_type", "format", "on_screen_text",
              "shows_product_ui", "cta", "trend_audio", "episodic", "duration", "brand_face", "person_face", "brand_dur", "person_dur", "brand_hook", "person_hook"]:
        table(f, lambda r, f=f: r.get(f), ext)
    out.append("\n## Founder cells by account type (the founder-led question)\n")
    table("founder_on_camera within founder_personal + founder_creator", lambda r: r.get("founder_on_camera") if r.get("account_type") in ("founder_personal", "founder_creator") else None, ext)
    table("account", lambda r: r["account"], ext)
    top = sorted(ext, key=lambda r: -r["ratio"])[:10]
    out.append("\n## Top 10 breakouts\n\n| ratio | account | format | hook_type | hook |\n|---|---|---|---|---|")
    for r in top:
        out.append(f"| {r['ratio']:.1f}x | {r['account']} | {r.get('format')} | {r.get('hook_type')} | {(r.get('hook_text') or '').replace('|','/')[:90]} |")
    # own posts: ANVIL os/forge/reels-own (render_section)
    import importlib.util
    _op = os.environ.get("REELS_OWN_MODULE") or os.path.join(HERE, "..", "..", "forge", "reels-own", "own_posts.py")
    if os.path.exists(_op):
        sys.dont_write_bytecode = True
        _os = importlib.util.spec_from_file_location("own_posts", _op); _om = importlib.util.module_from_spec(_os); _os.loader.exec_module(_om)
        out.append(_om.render_section("altego", base_rate=base, lab_share_rate=med([r.get("share_rate") for r in ext]),
                                      base_caveat="inflated: the external sample is stratified top-3/bottom-2, not every post"))
    else:
        out.append(f"\n## Our own posts\n\nENGINE MISSING: {_op} not found, so this section is not rendered. Own posts scored (legacy path): {len(own)}.\n")
    open(os.path.join(HERE, "FINDINGS.md"), "w", encoding="utf8").write("\n".join(out) + "\n")
    L = build_ledger(ext, own)
    json.dump(L, open(os.path.join(HERE, "hypotheses.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "hypotheses.md"), "w", encoding="utf8").write(render_ledger(L))
    print(f"scored {len(ext)} external rows / {len({r['account'] for r in ext})} accounts · {len(own)} own · ledger: "
          + ", ".join(f"{s}={sum(c['status']==s for c in L['claims'])}" for s in ("holding", "killed", "open")))

if __name__ == "__main__":
    main()
