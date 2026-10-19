"""Auctus reels lab: what beats an account's own median. Class C: deterministic, no model, no network. Idempotent.
Adapted from os/altego/startup-reels-lab/analyze.py (untouched). Same metric, same thresholds, same ledger rules.

Run: py -I os/auctus/reels-lab/analyze.py
Reads : corpus.jsonl
Writes: FINDINGS.md (tables), hypotheses.json (machine ledger), hypotheses.md (rendered ledger)

Metric = OUTLIER RATIO = views / the account's own median over its 35 most recent posts that are >= 7 days old
(`account_median_views_listed`). Breakout = ratio >= 2.0. Next to reach: like rate, share rate (repost_count / views)
and SAVE rate (save_count / views), the last two TikTok only. A cell with n < 5 is not evidence. Nothing here is causal.

Ledger status is computed, never hand-set:
  open     n < 5, or < 3 accounts, or the bootstrap can't separate the cell from the rest
  holding  n >= 5, >= 3 accounts, bootstrap P(direction) >= 0.90
  killed   n >= 5, >= 3 accounts, bootstrap P(direction) <= 0.10 (data points the other way)
Added here: `acct agree` = of the accounts that have rows both in and out of the cell, how many point the claimed way
on their own medians. The row bootstrap ignores clustering by account; this column is the check on that.
"""
import json, os, re, sys, random, statistics as st
from collections import defaultdict
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

HERE = os.path.dirname(os.path.abspath(__file__))
BREAK, MIN_N = 2.0, 5

def num(x): return x if isinstance(x, (int, float)) and not isinstance(x, bool) else None
def load():
    p = os.path.join(HERE, os.environ.get("LAB_CORPUS", "corpus.jsonl"))
    return [json.loads(l) for l in open(p, encoding="utf8") if l.strip()] if os.path.exists(p) else []

EP = re.compile(r"\b(ep(isode)?\.?\s*\d+|day\s*\d+|part\s*\d+|week\s*\d+|#\d+\b)", re.I)
def dur_bucket(d):
    if not num(d): return None
    return "<=15s" if d <= 15 else "16-30s" if d <= 30 else "31-60s" if d <= 60 else ">60s"
def derive(r):
    r["duration"] = dur_bucket(r.get("duration_s"))
    r["episodic"] = bool(EP.search(f"{r.get('caption') or ''} {r.get('hook_text') or ''}"))
    # confound control: the AI-ops sellers (builder- and buyer-audience) vs the vertical operator educators
    seg = "vertical" if r.get("audience") == "vertical_operator" else "aiops"
    for name, key in (("format", "format"), ("hook", "hook_type"), ("face", "face_in_first_second"), ("dur", "duration"),
                      ("num", "number_in_hook"), ("oncam", "founder_on_camera"), ("cta", "cta")):
        r[f"{seg}_{name}"] = r.get(key)
        r[f"{'aiops' if seg == 'vertical' else 'vertical'}_{name}"] = None
    # The AU templates are faceless text-on-dark videos. Their nearest cells: any faceless designed text/graphic post
    # (video or photo carousel), and the video-only subset.
    r["text_graphic"] = r.get("format") in ("motion_graphic", "list_graphic", "carousel") if r.get("format") else None
    r["text_graphic_video"] = r.get("format") in ("motion_graphic", "list_graphic") if r.get("format") else None
    return r

def score(rows):
    by = defaultdict(list)
    for r in rows:
        if num(r.get("views")) is not None and r["views"] >= 0: by[r["account"]].append(r)
    out = []
    for a, rs in by.items():
        if len(rs) < 3: continue
        med = rs[0].get("account_median_views_listed") or st.median(r["views"] for r in rs)
        for r in rs:
            r["ratio"] = r["views"] / med if med else None
            v = r["views"] or None
            r["like_rate"] = r["likes"] / v if v and num(r.get("likes")) is not None else None
            r["share_rate"] = r["repost_count"] / v if v and num(r.get("repost_count")) is not None else None
            r["save_rate"] = r["save_count"] / v if v and num(r.get("save_count")) is not None else None
            if r["ratio"] is not None: out.append(derive(r))
    return out

def med(v):
    v = [x for x in v if x is not None]
    return st.median(v) if v else None
def pct(x): return "-" if x is None else f"{x:.1%}"
def sh(rs): return sum(x["ratio"] >= BREAK for x in rs) / len(rs) if rs else None

def boot(a, b, sign, B=2000, seed=20261013):
    if not a or not b: return None
    rng = random.Random(seed); ra = [x["ratio"] for x in a]; rb = [x["ratio"] for x in b]; hit = 0
    for _ in range(B):
        ma = st.median(rng.choices(ra, k=len(ra))); mb = st.median(rng.choices(rb, k=len(rb)))
        hit += (ma > mb) if sign > 0 else (ma < mb)
    return hit / B

def boot_break(a, b, sign, B=2000, seed=20261013):
    """Secondary read: P that the cell's breakout share differs from the rest's in the claimed direction.
    Every post was labelled, so medians sit near 1.0x by construction and the tails carry more of the signal.
    Status still comes from the median bootstrap (same rule as the Alt. Ego lab); this is reported beside it."""
    if not a or not b: return None
    rng = random.Random(seed); ra = [x["ratio"] >= BREAK for x in a]; rb = [x["ratio"] >= BREAK for x in b]; hit = 0
    for _ in range(B):
        sa = sum(rng.choices(ra, k=len(ra))) / len(ra); sb = sum(rng.choices(rb, k=len(rb))) / len(rb)
        hit += (sa > sb) if sign > 0 else (sa < sb)
    return hit / B

# id, feature, value, sign (+ = cell beats the rest, - = cell lags), claim text. Each maps to a template decision.
CLAIMS = [
 ("A01", "number_in_hook", True, +1, "A number or statistic in the hook beats hooks without one (AU1, AU2, AU4, AU5)"),
 ("A01v", "vertical_num", True, +1, "Within the vertical (RE / mortgage) educators, a number in the hook beats none"),
 ("A02", "text_graphic", True, +1, "Faceless designed text/graphic posts (motion graphic, list graphic or photo carousel) beat the account's other posts (AU1, AU3, AU5)"),
 ("A02b", "text_graphic_video", True, +1, "Faceless text/graphic VIDEOS, carousels excluded, beat the account's other posts (the exact AU1/AU3/AU5 build)"),
 ("A02c", "format", "carousel", +1, "Photo carousels beat the account's other posts"),
 ("A03", "founder_on_camera", True, +1, "Founder on camera beats posts without the founder on camera"),
 ("A03v", "vertical_oncam", True, +1, "Within the vertical educators, the founder on camera beats posts without"),
 ("A04", "face_in_first_second", False, +1, "A faceless cover beats a face on the cover"),
 ("A04v", "vertical_face", False, +1, "Within the vertical educators (Auctus's buyers' feed), a faceless cover beats a face"),
 ("A04a", "aiops_face", False, +1, "Within the AI-ops sellers, a faceless cover beats a face"),
 ("A05", "screen_recording", True, +1, "Screen-recording posts beat the rest (AU4)"),
 ("A06", "client_proof", True, +1, "A named-client or specific client-result claim beats posts without one"),
 ("A07", "niche_callout", True, +1, "Naming the buyer's niche in the hook ('realtors', 'loan officers') beats a generic hook"),
 ("A08", "duration", "16-30s", +1, "16-30 seconds (the AU length) beats the other length buckets"),
 ("A08b", "duration", "<=15s", +1, "15 seconds or under beats longer cuts"),
 ("A08c", "duration", ">60s", -1, "Over 60 seconds lags"),
 ("A09", "cta", "none", +1, "No CTA beats any CTA on reach"),
 ("A10", "cta", "comment_keyword", +1, "A comment-keyword CTA ('comment X and I'll send it') beats the rest"),
 ("A11", "on_screen_text", True, +1, "An on-screen text overlay on the cover beats none"),
 ("A12", "hook_type", "question", -1, "Question hooks lag"),
 ("A13", "hook_type", "list", +1, "List hooks beat the rest"),
 ("A14", "hook_type", "contrarian", +1, "Contrarian hooks beat the rest"),
 ("A15", "hook_type", "how_to", +1, "How-to hooks beat the rest"),
 ("A16", "hook_type", "stat", +1, "A bare statistic as the hook ('It cost $10,936 to...') beats the rest (AU1, AU5)"),
 ("A17", "hook_type", "demo", +1, "Demo hooks ('I built X', 'watch this') beat the rest"),
 ("A18", "hook_type", "story", +1, "Story hooks (first-person narrative) beat the rest"),
 ("A19", "shows_product_ui", True, -1, "Software UI visible on the cover lags"),
 ("A20", "trend_audio", True, -1, "Borrowed / trending audio lags original sound"),
 ("A21", "format", "talking_head", +1, "Talking heads beat other formats"),
 ("A22", "format", "podcast_clip", +1, "Podcast clips beat other formats"),
 ("A23", "format", "green_screen", +1, "Green-screen (face over a screenshot or article) beats other formats"),
]
SAVE_CLAIMS = [
 ("S01", "number_in_hook", True, +1, "A number in the hook earns a higher save rate (save_count / views, TikTok)"),
 ("S02", "hook_type", "list", +1, "List hooks earn a higher save rate"),
 ("S03", "cta", "comment_keyword", +1, "Comment-keyword CTAs earn a higher save rate"),
 ("S04", "text_graphic", True, +1, "Faceless text/graphic posts earn a higher save rate"),
]

def matches(r, f, v):
    x = r.get(f)
    return x is not None and x == v

def acct_agree(rows, f, v, sign, metric):
    by = defaultdict(lambda: ([], []))
    for r in rows:
        if r.get(f) is None or r.get(metric) is None: continue
        by[r["account"]][0 if matches(r, f, v) else 1].append(r[metric])
    both = [(a, b) for a, b in by.values() if a and b]
    agree = sum((st.median(a) > st.median(b)) if sign > 0 else (st.median(a) < st.median(b)) for a, b in both)
    return agree, len(both)

def evaluate(rows, f, v, sign, metric="ratio"):
    cell = [r for r in rows if matches(r, f, v) and r.get(metric) is not None]
    rest = [r for r in rows if r.get(f) is not None and not matches(r, f, v) and r.get(metric) is not None]
    n, nacc = len(cell), len({r["account"] for r in cell})
    ag, tot = acct_agree(rows, f, v, sign, metric)
    res = {"n": n, "n_accounts": nacc, "n_rest": len(rest), "acct_agree": f"{ag}/{tot}"}
    if not cell or not rest: return {**res, "effect": None, "P": None, "confidence": "none", "status": "open", "why": "no data"}
    mc, mr = med([r[metric] for r in cell]), med([r[metric] for r in rest])
    if metric == "ratio":
        eff = {"cell_median_ratio": round(mc, 2), "rest_median_ratio": round(mr, 2),
               "cell_breakout": round(sh(cell), 2), "rest_breakout": round(sh(rest), 2)}
        P = boot(cell, rest, sign)
        eff["P_breakout"] = round(boot_break(cell, rest, sign), 3)
    else:
        eff = {"cell_median": round(mc, 4), "rest_median": round(mr, 4)}
        P = boot([dict(ratio=r[metric]) for r in cell], [dict(ratio=r[metric]) for r in rest], sign)
    if n < MIN_N: status, why = "open", f"n={n} < {MIN_N}: not evidence"
    elif nacc < 3: status, why = "open", f"only {nacc} accounts: one account is an anecdote"
    elif P >= 0.90: status, why = "holding", f"P(direction)={P:.2f}"
    elif P <= 0.10: status, why = "killed", f"P(direction)={P:.2f}: data points the other way"
    else: status, why = "open", f"P(direction)={P:.2f}: can't separate"
    conf = "none" if status == "open" and n < MIN_N else ("high" if P >= .97 or P <= .03 else "medium" if P >= .90 or P <= .10 else "low")
    return {**res, "effect": eff, "P": round(P, 3), "confidence": conf, "status": status, "why": why}

def ledger(rows):
    claims = []
    for table, metric in ((CLAIMS, "ratio"), (SAVE_CLAIMS, "save_rate")):
        for cid, f, v, sign, text in table:
            claims.append({"id": cid, "claim": text, "feature": f, "value": v, "direction": "beats" if sign > 0 else "lags",
                           "metric": metric, **evaluate(rows, f, v, sign, metric)})
    return {"generated_by": "analyze.py", "rows_scored": len(rows), "claims": claims}

def render_ledger(L):
    o = ["# Hypothesis ledger (Auctus reels lab)", "",
         "Generated by `analyze.py`; do not hand-edit. Machine copy: `hypotheses.json`.",
         f"Rows scored: {L['rows_scored']}. Status: **holding** = n>=5, >=3 accounts, bootstrap P(direction) of the median >=0.90 · **killed** = same, P<=0.10 · **open** = anything else. n<5 is not evidence. `acct agree` = accounts whose own cell median points the claimed way / accounts with rows on both sides. The (P ...) after the breakout shares is the same bootstrap run on breakout share; it is a second read, not the status rule.", "",
         "| id | claim | n (accts) | effect | P | acct agree | conf | status |", "|---|---|---|---|---|---|---|---|"]
    for c in L["claims"]:
        e = c.get("effect") or {}
        if c["metric"] == "ratio" and e: eff = f"{e['cell_median_ratio']}x vs {e['rest_median_ratio']}x · breakout {e['cell_breakout']:.0%} vs {e['rest_breakout']:.0%} (P {e['P_breakout']})"
        elif e: eff = f"{e['cell_median']:.2%} vs {e['rest_median']:.2%} save rate"
        else: eff = "-"
        o.append(f"| {c['id']} | {c['claim']} | {c['n']} ({c['n_accounts']}) | {eff} | {c.get('P') if c.get('P') is not None else '-'} | {c['acct_agree']} | {c.get('confidence','-')} | **{c['status']}**{' (not evidence)' if c['n'] < MIN_N else ''} |")
    return "\n".join(o) + "\n"

def main():
    allr = load(); rows = score(allr)
    base = sum(r["ratio"] >= BREAK for r in rows) / len(rows) if rows else 0
    out = ["# Auctus reels: what beats an account's own median\n",
           f"Rows {len(allr)} · scored {len(rows)} across {len({r['account'] for r in rows})} accounts "
           f"({sum(r['platform']=='tiktok' for r in rows)} TikTok, {sum(r['platform']=='youtube' for r in rows)} YouTube Shorts) · "
           f"breakout = >= {BREAK}x own median (35 most recent posts at least 7 days old) · base breakout rate {base:.0%} · "
           f"save and share rate available on {sum(r.get('save_rate') is not None for r in rows)} rows (TikTok only)\n",
           "Cells with n<5 are marked `*` and are not evidence. Every post on each account was labelled, not a top/bottom sample, "
           "so the base breakout rate is the natural one (the Alt. Ego lab's 54% came from its stratified sample). "
           "`lift` = cell breakout share / base breakout rate. Labels were made blind to views.\n"]
    def table(name, keyf, rs_all, note=""):
        g = defaultdict(list)
        for r in rs_all:
            k = keyf(r)
            if k is not None: g[str(k)].append(r)
        if not g: return
        out.append(f"\n## {name}\n" + (f"\n{note}\n" if note else "") +
                   "\n| value | n | accts | median ratio | breakout share | lift | like rate | share rate | save rate |\n|---|---|---|---|---|---|---|---|---|")
        for k, rs in sorted(g.items(), key=lambda kv: -med([x["ratio"] for x in kv[1]])):
            s = sh(rs)
            out.append(f"| {k}{'*' if len(rs) < MIN_N else ''} | {len(rs)} | {len({x['account'] for x in rs})} | {med([x['ratio'] for x in rs]):.2f}x | {s:.0%} | {s/base if base else 0:.2f} | "
                       f"{pct(med([x['like_rate'] for x in rs]))} | {pct(med([x['share_rate'] for x in rs]))} | {pct(med([x['save_rate'] for x in rs]))} |")
    for f in ["audience", "account_type", "platform", "founder_on_camera", "face_in_first_second", "hook_type", "format", "text_graphic", "text_graphic_video",
              "on_screen_text", "number_in_hook", "screen_recording", "shows_product_ui", "client_proof", "niche_callout", "cta",
              "trend_audio", "episodic", "duration"]:
        table(f, lambda r, f=f: r.get(f), rows)
    out.append("\n# Split by audience (confound control)\n\n`vertical` = the real-estate and mortgage educators (Auctus's buyers watch these). "
               "`aiops` = the AI-automation sellers, most of whom teach builders, not buyers. A pattern that only holds in `aiops` may be a builder-audience pattern.\n")
    for seg in ("vertical", "aiops"):
        for name in ("format", "hook", "face", "oncam", "num", "dur", "cta"):
            table(f"{seg}_{name}", lambda r, k=f"{seg}_{name}": r.get(k), rows)
    table("account", lambda r: r["account"], rows)
    top = sorted(rows, key=lambda r: -r["ratio"])[:12]
    out.append("\n## Top 12 breakouts\n\n| ratio | account | format | hook_type | num | hook |\n|---|---|---|---|---|---|")
    for r in top:
        out.append(f"| {r['ratio']:.1f}x | {r['account']} | {r.get('format')} | {r.get('hook_type')} | {r.get('number_in_hook')} | {(r.get('hook_text') or '').replace('|','/')[:90]} |")
    L = ledger(rows)
    out.append("\n## Hypothesis ledger (summary; full table in `hypotheses.md`)\n")
    out.append(render_ledger(L).split("\n", 4)[4])
    # own posts: ANVIL os/forge/reels-own (render_section)
    import importlib.util
    _op = os.environ.get("REELS_OWN_MODULE") or os.path.join(HERE, "..", "..", "forge", "reels-own", "own_posts.py")
    if os.path.exists(_op):
        sys.dont_write_bytecode = True
        _os = importlib.util.spec_from_file_location("own_posts", _op); _om = importlib.util.module_from_spec(_os); _os.loader.exec_module(_om)
        out.append(_om.render_section("auctus", base_rate=base, lab_save_rate=med([r.get("save_rate") for r in rows]),
                                      lab_share_rate=med([r.get("share_rate") for r in rows])))
    open(os.path.join(HERE, "FINDINGS.md"), "w", encoding="utf8").write("\n".join(out) + "\n")
    json.dump(L, open(os.path.join(HERE, "hypotheses.json"), "w", encoding="utf8"), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, "hypotheses.md"), "w", encoding="utf8").write(render_ledger(L))
    print(f"scored {len(rows)} rows / {len({r['account'] for r in rows})} accounts · base breakout {base:.0%} · ledger: "
          + ", ".join(f"{s}={sum(c['status']==s for c in L['claims'])}" for s in ("holding", "killed", "open")))

if __name__ == "__main__":
    main()
