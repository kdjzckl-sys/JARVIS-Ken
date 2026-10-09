"""Showcase lab, step 3: merge -> features.jsonl -> FINDINGS.md -> LESSONS.md. Class C (no model, no network).

Merges raw/*.json (public metadata) + extract.jsonl (ffmpeg measures) + labels.json (hand labels from the contact
sheets) into features.jsonl, scores every video, and maintains the lesson ledger.

Score (same convention as startup-reels-lab):
  reach   = views / the account's median over its ~35 most recent listed posts (listing re-pulled each collect)
  like    = likes / views
A cell with n < 5 is an anecdote. Nothing here is causal: sampling is a contrast design (top/median/bottom).

Lesson ledger rules (lessons.json -> LESSONS.md). ONLY this script writes them:
  candidate   a (feature, level) cell inside the product-showcase subset, n >= 5 and >= 3 accounts
  lesson      candidate with bootstrap P(cell median log-reach > rest) >= 0.90 (wins) or <= 0.10 (loses)
  revision    if a lesson's direction flips, or its effect moves by > 50% or n doubles, the bullet is REPLACED
              with the new numbers plus a dated note of what it said before (never duplicated)
  retired     a lesson whose cell falls back inside 0.10 < P < 0.90 is struck through with a dated note
  own posts   once account `altego` has >= 20 scored rows, its own cells replace the external ones (prior kept)
Usage: python analyze.py
"""
import json, os, re, glob, math, random, statistics as st, datetime
from collections import defaultdict
S = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()
MIN_N, MIN_ACCTS, BOOT = 5, 3, 2000
random.seed(20261007)

def load():
    labels = json.load(open(os.path.join(S, "labels.json"), encoding="utf-8")) if os.path.exists(os.path.join(S, "labels.json")) else {}
    ex = {}
    if os.path.exists(os.path.join(S, "extract.jsonl")):
        for l in open(os.path.join(S, "extract.jsonl"), encoding="utf-8"):
            if l.strip(): r = json.loads(l); ex[r["id"]] = r
    rows = []
    for fn in sorted(glob.glob(os.path.join(S, "raw", "*.json"))):
        a = json.load(open(fn, encoding="utf-8"))
        med = a.get("median_views_listed")
        refreshed = a.get("listing_views_refreshed") or {}
        for v in a["videos"]:
            e = ex.get(v["id"], {})
            if e.get("status") != "ok": continue
            L = labels.get(v["id"])
            views = refreshed.get(v["id"]) or v.get("view_count")
            r = {"id": v["id"], "account": a["handle"], "platform": a["platform"], "cohort": a.get("cohort"),
                 "url": v.get("url"), "date": v.get("upload_date"), "views": views, "likes": v.get("like_count"),
                 "comments": v.get("comment_count"), "reposts": v.get("repost_count"),
                 "followers": v.get("channel_follower_count"), "caption": (v.get("title") if a["platform"] == "youtube" else v.get("description")),
                 "audio_track": v.get("track"), "account_median_views": med, "account_listed_n": a.get("listed_n"),
                 "reach": round(views / med, 3) if views is not None and med else None,
                 "like_rate": round(v["like_count"] / views, 4) if v.get("like_count") is not None and views else None,
                 **{k: e.get(k) for k in ["duration_s", "aspect", "width", "height", "n_cuts", "cuts_per_10s", "shot_median_s",
                                          "shot_mean_s", "shot_max_s", "first_cut_s", "cuts_first_3s", "ti_mean", "ti_in_shot",
                                          "ti_first_3s", "si_mean", "yavg", "sat", "has_audio", "lufs", "lufs_first_s", "lra",
                                          "asr_track", "speech_words", "speech_wps", "sheet"]},
                 "labels": L, "labeled": L is not None,
                 "lineage": {"metrics": f"yt-dlp public metadata, sampled {v.get('sampled_on')}, listing {a.get('collected')}",
                             "measures": f"ffmpeg scdet/siti/signalstats/ebur128 on 240px proxy, {e.get('extracted')}",
                             "speech": "platform ASR caption track (proxy; null = no track exposed, not 'no speech')",
                             "labels": "hand-labeled from keyframes/<id>.jpg contact sheet (stills at 0.1/1/2/3s + after each cut); "
                                       "transitions and UI pace are inferred from stills + cut timing, not watched in motion"}}
            cap = (r["caption"] or "").lower()
            r["caption_share_prompt"] = bool(re.search(r"send (this|it) to|tag (a|someone|your|the)|share (this|with)|send to (a|your)", cap))
            r["caption_link_in_bio"] = "link in bio" in cap or "link in our bio" in cap
            if L: r.update({k: L.get(k) for k in LABEL_KEYS})
            rows.append(r)
    return rows

LABEL_KEYS = ["shows_product", "format", "framing", "framing_all", "product_first_s", "ui_pace", "transition", "text_style",
              "text_size", "text_place", "first_frame_words", "font_class", "grade", "brand_color", "hook", "cta", "audio_mode", "human", "notes"]

def dur_b(d): return None if d is None else ("<=10s" if d <= 10 else "10-20s" if d <= 20 else "20-35s" if d <= 35 else "35-60s" if d <= 60 else ">60s")
def shot_b(s): return None if s is None else ("<1.0s" if s < 1 else "1.0-2.0s" if s < 2 else "2.0-3.5s" if s < 3.5 else "3.5-6s" if s < 6 else ">=6s (one take)")
def c3_b(c): return None if c is None else ("0 cuts" if c == 0 else "1-2 cuts" if c <= 2 else "3+ cuts")
def pf_b(p): return None if p is None else ("0s (first frame)" if p < 0.5 else "0.5-2s" if p <= 2 else "2-5s" if p <= 5 else ">5s")
def wps_b(w): return None if w is None else ("no/low speech (<0.8 w/s)" if w < 0.8 else "speech 0.8-2.2 w/s" if w < 2.2 else "fast speech >=2.2 w/s")
def ti_b(t): return None if t is None else ("calm (TI<8)" if t < 8 else "moderate (TI 8-16)" if t < 16 else "high motion (TI>=16)")
def y_b(y): return None if y is None else ("dark (Y<85)" if y < 85 else "mid" if y < 150 else "light (Y>=150)")
def fw_b(w): return None if w is None else ("0 words" if w == 0 else "1-6 words" if w <= 6 else "7-14 words" if w <= 14 else "15+ words")

FEATURES = {  # name -> (getter, subset) ; subset "showcase" = shows_product True, "all" = every row
    "shows_product": (lambda r: r.get("shows_product"), "all"),
    "format": (lambda r: r.get("format"), "all"),
    "duration": (lambda r: dur_b(r.get("duration_s")), "showcase"),
    "median_shot_length": (lambda r: shot_b(r.get("shot_median_s")), "showcase"),
    "cuts_in_first_3s": (lambda r: c3_b(r.get("cuts_first_3s")), "showcase"),
    "in_shot_motion": (lambda r: ti_b(r.get("ti_in_shot")), "showcase"),
    "framing": (lambda r: r.get("framing"), "showcase"),
    "product_first_appears": (lambda r: pf_b(r.get("product_first_s")), "showcase"),
    "ui_pace": (lambda r: r.get("ui_pace"), "showcase"),
    "transition": (lambda r: r.get("transition"), "showcase"),
    "text_style": (lambda r: r.get("text_style"), "showcase"),
    "text_size": (lambda r: r.get("text_size"), "showcase"),
    "text_place": (lambda r: r.get("text_place"), "showcase"),
    "first_frame_words": (lambda r: fw_b(r.get("first_frame_words")), "showcase"),
    "font_class": (lambda r: r.get("font_class"), "showcase"),
    "grade": (lambda r: r.get("grade"), "showcase"),
    "brightness_measured": (lambda r: y_b(r.get("yavg")), "showcase"),
    "hook": (lambda r: r.get("hook"), "showcase"),
    "cta": (lambda r: r.get("cta"), "showcase"),
    "audio_mode": (lambda r: r.get("audio_mode"), "showcase"),
    "speech_rate_asr": (lambda r: wps_b(r.get("speech_wps")), "showcase"),
    "human": (lambda r: r.get("human"), "showcase"),
    "aspect": (lambda r: r.get("aspect"), "showcase"),
    "caption_share_prompt": (lambda r: r.get("caption_share_prompt"), "all"),
    "caption_link_in_bio": (lambda r: r.get("caption_link_in_bio"), "all"),
    "cohort": (lambda r: r.get("cohort"), "all"),
}

def lg(x): return math.log2(x) if x and x > 0 else None

def boot_p(cell, rest):
    """P(median log-reach of cell > median log-reach of rest), by resampling both."""
    if len(cell) < 2 or len(rest) < 2: return None
    w = 0
    for _ in range(BOOT):
        a = st.median(random.choices(cell, k=len(cell))); b = st.median(random.choices(rest, k=len(rest)))
        w += a > b
    return round(w / BOOT, 3)

def table(rows, feat):
    get, subset = FEATURES[feat]
    pool = [r for r in rows if r.get("reach") and (subset == "all" or r.get("shows_product") is True)]
    cells = defaultdict(list)
    for r in pool:
        v = get(r)
        if v is None or v == []: continue
        cells[str(v)].append(r)
    out = []
    for lvl, rs in cells.items():
        rest = [lg(r["reach"]) for r in pool if str(get(r)) != lvl and get(r) is not None]
        lr = [lg(r["reach"]) for r in rs]
        likes = [r["like_rate"] for r in rs if r.get("like_rate") is not None]
        rest_rows = [r for r in pool if str(get(r)) != lvl and get(r) is not None]
        out.append({"feature": feat, "level": lvl, "subset": subset, "n": len(rs), "accounts": len({r["account"] for r in rs}),
                    "rest_n": len(rest_rows), "rest_accounts": len({r["account"] for r in rest_rows}),
                    "median_reach": round(st.median(r["reach"] for r in rs), 2),
                    "rest_median_reach": round(st.median(r["reach"] for r in rest_rows), 2) if rest_rows else None,
                    "breakout_rate": round(sum(r["reach"] >= 2 for r in rs) / len(rs), 2),
                    "median_like_rate": round(st.median(likes), 4) if likes else None,
                    "rest_like_rate": round(st.median([r["like_rate"] for r in rest_rows if r.get("like_rate") is not None]), 4) if rest_rows else None,
                    "within_x": within(pool, get, lvl)[0], "within_k": within(pool, get, lvl)[1], "within_agree": within(pool, get, lvl)[2],
                    "p_better": boot_p(lr, rest), "examples": [r["url"] for r in sorted(rs, key=lambda r: -r["reach"])[:3]],
                    "anecdote": len(rs) < MIN_N})
    return sorted(out, key=lambda c: -c["median_reach"])

def within(pool, get, lvl):
    """Account fixed-effects check: per account that has posts both in and out of the cell, the difference in median
    log2 reach (in - out); returns (2**mean difference, k accounts, share of accounts agreeing with the sign)."""
    diffs = []
    for acct in {r["account"] for r in pool}:
        rs = [r for r in pool if r["account"] == acct and get(r) is not None]
        a = [lg(r["reach"]) for r in rs if str(get(r)) == lvl]
        b = [lg(r["reach"]) for r in rs if str(get(r)) != lvl]
        if a and b: diffs.append(st.median(a) - st.median(b))
    if not diffs: return None, 0, None
    m = st.mean(diffs)
    agree = sum((d > 0) == (m > 0) for d in diffs if d != 0) / max(1, sum(1 for d in diffs if d != 0))
    return round(2 ** m, 2), len(diffs), round(agree, 2)

def fmt_cell(c):
    a = " *(anecdote, n<5)*" if c["anecdote"] else ""
    lr = f"{c['median_like_rate']*100:.1f}%" if c["median_like_rate"] is not None else "n/a"
    return (f"| {c['level']} | {c['n']} | {c['accounts']} | {c['median_reach']}x | {c['rest_median_reach']}x | "
            f"{int(c['breakout_rate']*100)}% | {lr} | {c['p_better'] if c['p_better'] is not None else 'n/a'} | "
            f"{(str(c['within_x']) + 'x / ' + str(c['within_k'])) if c['within_x'] else 'n/a'} |{a}")

def robust(rows, feat, level):
    """Sensitivity: does the cell still beat the rest once posts at >100x (likely paid/boosted or event-driven) are dropped?"""
    t = [c for c in table([r for r in rows if r["reach"] is None or r["reach"] <= 100], feat) if c["level"] == level]
    if not t or t[0]["p_better"] is None: return "n/a (cell empty without >100x posts)", None
    c = t[0]
    return f"without >100x posts: {c['median_reach']}x vs {c['rest_median_reach']}x, n={c['n']}, P={c['p_better']}", c["p_better"]

def lessons(cells, rows=None):
    path = os.path.join(S, "lessons.json")
    led = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    live = set()
    for c in cells:
        if c["anecdote"] or c["accounts"] < MIN_ACCTS or c["p_better"] is None: continue
        if c["rest_n"] < MIN_N or c["rest_accounts"] < MIN_ACCTS: continue   # the comparison side must be evidence too
        if not (c["p_better"] >= 0.9 or c["p_better"] <= 0.1): continue
        if c["within_k"] >= 3 and c["within_x"] and ((c["p_better"] >= 0.9) != (c["within_x"] > 1)): continue  # pooled and within-account disagree
        key = f"{c['feature']}={c['level']}"; live.add(key)
        d = "wins" if c["p_better"] >= 0.9 else "loses"
        eff = round(c["median_reach"] / c["rest_median_reach"], 2) if c["rest_median_reach"] else None
        lr = f", like rate {c['median_like_rate']*100:.1f}% vs {c['rest_like_rate']*100:.1f}%" if c["median_like_rate"] is not None and c["rest_like_rate"] is not None else ""
        text = (f"In product-showcase posts" if c["subset"] == "showcase" else "Across all sampled posts") + \
               f", **{c['feature']} = {c['level']}** {d}: median reach {c['median_reach']}x vs {c['rest_median_reach']}x for the rest " \
               f"({eff}x effect; n={c['n']}, {c['accounts']} accounts, breakout rate {int(c['breakout_rate']*100)}%{lr}; P(better)={c['p_better']}; "                f"within-account {c['within_x']}x across {c['within_k']} accounts, {int((c['within_agree'] or 0)*100)}% agree)."
        if rows is not None:
            note, p2 = robust(rows, c["feature"], c["level"])
            holds = p2 is not None and ((d == "wins" and p2 >= 0.8) or (d == "loses" and p2 <= 0.2))
            text = ("" if holds else "**FRAGILE** (does not survive dropping >100x posts). ") + text + " Sensitivity: " + note + "."
        ev = {"field": c["feature"], "level": c["level"], "n": c["n"], "accounts": c["accounts"], "effect": eff,
              "p_better": c["p_better"], "examples": c["examples"]}
        old = led.get(key)
        if not old:
            led[key] = {"text": text, "dir": d, "added": TODAY, "revised": None, "status": "active", "evidence": ev, "history": []}
        else:
            oe = old["evidence"]
            flip = old["dir"] != d
            moved = oe.get("effect") and eff and abs(eff - oe["effect"]) / oe["effect"] > 0.5
            grew = c["n"] >= 2 * oe.get("n", 0)
            if old["status"] != "active" or flip or moved or grew:
                old["history"].append(f"{TODAY}: replaced; previously said: {old['text']}")
                old.update({"text": text, "dir": d, "revised": TODAY, "status": "active", "evidence": ev})
            else:
                old["evidence"].update({"n": c["n"], "p_better": c["p_better"], "examples": c["examples"]})
    for k, v in led.items():
        if k not in live and v["status"] == "active":
            v["status"] = "retired"; v["history"].append(f"{TODAY}: retired; the cell no longer separates (n or P fell below the gate)")
    json.dump(led, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return led

def main():
    rows = load()
    with open(os.path.join(S, "features.jsonl"), "w", encoding="utf-8") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    lab = [r for r in rows if r["labeled"]]
    show = [r for r in lab if r.get("shows_product")]
    cells = []
    md = [f"# Showcase lab findings ({TODAY})", "",
          f"Generated by `analyze.py`. {len(rows)} measured videos, {len(lab)} labeled, {len(show)} show the product, "
          f"{len({r['account'] for r in rows})} accounts. reach = views / the account's own 35-post median; "
          "P = bootstrap P(cell median log-reach > rest). Cells with n<5 are anecdotes. Not causal.", ""]
    for feat in FEATURES:
        t = table(lab, feat)
        if not t: continue
        cells += t
        md += [f"## {feat} ({'all labeled posts' if FEATURES[feat][1] == 'all' else 'product-showcase posts'})", "",
               "| level | n | accts | median reach | rest | breakout >=2x | like rate | P(better) | within-account x / k |", "|---|---|---|---|---|---|---|---|---|"]
        md += [fmt_cell(c) for c in t] + [""]
    # deterministic pacing numbers for the playbook, by reach tercile within showcase posts
    if show:
        s = sorted(show, key=lambda r: r["reach"])
        k = max(1, len(s) // 3)
        def summ(rs, key):
            xs = [r[key] for r in rs if r.get(key) is not None]
            return round(st.median(xs), 2) if xs else None
        md += ["## Pacing by reach tercile (product-showcase posts, medians)", "",
               "| tercile | n | reach | duration s | median shot s | cuts/10s | cuts first 3s | product first s | in-shot TI | brightness Y | LUFS |",
               "|---|---|---|---|---|---|---|---|---|---|---|"]
        for name, rs in [("bottom", s[:k]), ("middle", s[k:-k]), ("top", s[-k:])]:
            md.append(f"| {name} | {len(rs)} | {summ(rs,'reach')}x | {summ(rs,'duration_s')} | {summ(rs,'shot_median_s')} | {summ(rs,'cuts_per_10s')} | "
                      f"{summ(rs,'cuts_first_3s')} | {summ(rs,'product_first_s')} | {summ(rs,'ti_in_shot')} | {summ(rs,'yavg')} | {summ(rs,'lufs')} |")
        md.append("")
    open(os.path.join(S, "FINDINGS.md"), "w", encoding="utf-8").write("\n".join(md))
    json.dump(cells, open(os.path.join(S, "cells.json"), "w", encoding="utf-8"), indent=1)
    led = lessons(cells, lab)
    act = sorted([(k, v) for k, v in led.items() if v["status"] == "active"], key=lambda kv: -abs(math.log2(kv[1]["evidence"]["effect"] or 1)))
    ret = [(k, v) for k, v in led.items() if v["status"] != "active"]
    L = ["# Showcase lab: lesson ledger", "",
         "Written ONLY by `analyze.py` (rules in its docstring). One lesson per bullet, each with its evidence "
         "(field, n, accounts, effect = cell median reach / rest median reach, bootstrap P, and the account fixed-effects check). "
         "A cell becomes a lesson only if pooled P >= 0.90 (or <= 0.10), n >= 5 across >= 3 accounts, and the within-account "
         "direction agrees whenever >= 3 accounts have posts on both sides. A revised lesson replaces its "
         "old bullet and keeps a dated note of what it used to say. Hand edits are overwritten on the next run.", "",
         f"Last run: {TODAY}. Corpus: {len(rows)} measured / {len(lab)} labeled / {len(show)} product-showcase videos, "
         f"{len({r['account'] for r in rows})} accounts.", "", "## Active lessons (largest effect first)", ""]
    for k, v in act:
        e = v["evidence"]
        note = f" _(revised {v['revised']}; {v['history'][-1].split('; ',1)[1][:160]}...)_" if v.get("revised") else ""
        L.append(f"- [{v['added']}] {v['text']} Examples: {', '.join(e['examples'][:3])}{note}")
    if not act: L.append("- none yet: no cell passed n>=5, >=3 accounts and P>=0.90 / <=0.10")
    L += ["", "## Retired or replaced", ""]
    L += [f"- ~~{v['text']}~~ {v['history'][-1]}" for k, v in ret] or ["- none"]
    L += ["", "## To be overruled by our own posts", "",
          "Alt. Ego has posted 0 reels (2026-10-07). Every lesson above is borrowed from other accounts. Once our posts are "
          "registered with `/posted` (areas/content/altego/performance.jsonl) and measured with `python extract.py --local`, "
          "an `altego` cell with n >= 5 replaces the external cell for that lesson, and the external number is kept as the prior. "
          "Until then these are hypotheses to test, not rules about our audience. First tests to run against our own numbers:", "",
          "- product framing (phone mockup vs full-screen recording) on the same hook, two posts a few days apart",
          "- when the product first appears (first frame vs after a 2-3s identity hook)",
          "- UI playback speed (1.0x readable vs montage) judged on 3s hold and watch-through, not views alone", ""]
    open(os.path.join(S, "LESSONS.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"{len(rows)} rows, {len(lab)} labeled, {len(show)} showcase; {len(act)} active lessons, {len(ret)} retired")

if __name__ == "__main__":
    main()
