#!/usr/bin/env python3
"""PRISM production-time preflight. Class C: deterministic, offline, no model call, no network.

Scores a finished cut or a script spec against the GATED rules only:
  - showcase-lab/lessons.json : status=active lessons. A lesson whose text starts **FRAGILE** is NOT gated.
  - startup-reels-lab/hypotheses.json : status holding or killed, n>=5, >=3 accounts, confidence != none
    (the lab's own gate: bootstrap P(direction) >= 0.90 or <= 0.10). For a KILLED claim the opposite direction is the rule.
Everything else (FRAGILE lessons, open claims, n<5 cells, un-gated cells) prints as HYPOTHESIS and can never flag.
House checks (Kenneth's standing rules, platform facts, rights) print in their own block and are not lab evidence.

Statuses: PASS (complies) | FLAG (in a gated losing cell; for a yes/no field, on the losing side)
          MISS (a gated winning cell of a multi-level field is unused, and no other gated winner in that field is used)
          N/A (rule measured on a scope this cut is outside: product-showcase posts, person-led or brand accounts)
          UNKNOWN (the spec does not carry the field) | HYP (not gated)

Reads both labs READ-ONLY and never writes into a lab folder. Writes only runs/<date>.txt and runs/<date>.json here.
A spec is a JSON file in specs/ (see any of them). Values come from, in order: derived (scene.mjs / timeline.json /
measured json / script .md / ffprobe), then the spec's declared `labels` (declared wins and a disagreement is printed).

usage (from anywhere):
  python -I os/altego/preflight/preflight.py                  # every spec in specs/
  python -I os/altego/preflight/preflight.py specs/cut-x.json # one or more specs
  flags: --no-probe (skip ffprobe)  --summary (table only)  --no-save
"""
import json, os, re, subprocess, sys, statistics as st, datetime, glob, html

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ALTEGO = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(ALTEGO))
SC = os.path.join(ALTEGO, "showcase-lab")
SR = os.path.join(ALTEGO, "startup-reels-lab")

# ---- buckets: copied verbatim from showcase-lab/analyze.py (lines 70-77) and startup-reels-lab/analyze.py (dur_bucket, EP)
# Durations are rounded to 0.1s before bucketing: ffprobe reports AAC padding (15.02s for a 450-frame cut), and the corpus
# durations are platform-listed values, so a designed 15.0s cut must land in <=15s.
def r1(d): return None if d is None else round(float(d), 1)
def dur_b(d): d = r1(d); return None if d is None else ("<=10s" if d <= 10 else "10-20s" if d <= 20 else "20-35s" if d <= 35 else "35-60s" if d <= 60 else ">60s")
def shot_b(s): return None if s is None else ("<1.0s" if s < 1 else "1.0-2.0s" if s < 2 else "2.0-3.5s" if s < 3.5 else "3.5-6s" if s < 6 else ">=6s (one take)")
def c3_b(c): return None if c is None else ("0 cuts" if c == 0 else "1-2 cuts" if c <= 2 else "3+ cuts")
def pf_b(p): return None if p is None else ("0s (first frame)" if p < 0.5 else "0.5-2s" if p <= 2 else "2-5s" if p <= 5 else ">5s")
def fw_b(w): return None if w is None else ("0 words" if w == 0 else "1-6 words" if w <= 6 else "7-14 words" if w <= 14 else "15+ words")
def sr_dur(d): d = r1(d); return None if not d else ("<=15s" if d <= 15 else "16-30s" if d <= 30 else "31-60s" if d <= 60 else ">60s")
EP = re.compile(r"\b(ep(isode)?\.?\s*\d+|day\s*\d+|part\s*\d+|week\s*\d+|#\d+\b)", re.I)
SHARE = re.compile(r"send (this|it) to|tag (a|someone|your|the)|share (this|with)|send to (a|your)")  # showcase analyze.py

# Fixed caveats quoted from the labs' own docs, attached to the evidence line of a gated rule.
CAVEATS = {
    "SR:H12": "pooled across account types: the True side is founder accounts only (startup-reels-lab/sources.md); "
              "inside brand accounts face vs faceless is H05b, OPEN",
    "SR:H05": "inside brand accounts this is H05b (1.39x vs 1.99x, P 0.436): OPEN, not settled",
    "SC:grade=dark": "a hand label; the MEASURED dark cell (Y<85) is 1.64x vs 2.08x, P 0.406 (cells.json)",
    "SC:product_first_appears=2-5s": "softens to P 0.166 without >100x posts (PLAYBOOK)",
    "SC:text_style=tiktok_native": "softens to P 0.862 without >100x posts (PLAYBOOK)",
}

def rel(p): return os.path.relpath(p, ROOT).replace("\\", "/")
def rp(p): return p if os.path.isabs(p) else os.path.join(ROOT, p)
def f2(x): return "-" if x is None else (f"{x:.2f}" if isinstance(x, float) else str(x))

# ------------------------------------------------------------------ rules
def load_rules():
    lessons = json.load(open(os.path.join(SC, "lessons.json"), encoding="utf-8"))
    cells = json.load(open(os.path.join(SC, "cells.json"), encoding="utf-8"))
    cell = {(c["feature"], str(c["level"])): c for c in cells}
    sc_rules = []
    for key, L in lessons.items():
        if L.get("status") != "active": continue
        ev = L["evidence"]; f, lv = ev["field"], str(ev["level"])
        c = cell.get((f, lv), {})
        sens = re.search(r"Sensitivity: (.*?)\.\s*$", L["text"])
        sc_rules.append({
            "src": "SC", "key": f"SC:{f}={lv}", "field": f, "level": lv, "dir": L["dir"],
            "scope": c.get("subset", "showcase"), "fragile": L["text"].lstrip().startswith("**FRAGILE**"),
            "evidence": (f"{f2(c.get('median_reach'))}x vs {f2(c.get('rest_median_reach'))}x ({ev['effect']}x), "
                         f"n={ev['n']}/{ev['accounts']} accts, P(better)={ev['p_better']}, "
                         f"within {f2(c.get('within_x'))}x k={c.get('within_k')}"
                         + (f"; drop>100x: {sens.group(1)}" if sens else "") + "  [showcase-lab/LESSONS.md]")})
    hyp = json.load(open(os.path.join(SR, "hypotheses.json"), encoding="utf-8"))
    sr_rules, sr_open = [], []
    for c in hyp["claims"]:
        e = c["effect"]; sign = 1 if c["direction"] == "beats" else -1
        gated = c["status"] in ("holding", "killed") and c["n"] >= 5 and c["n_accounts"] >= 3 and c["confidence"] != "none"
        if c["status"] == "killed": sign = -sign
        if c["metric"] == "share_rate":
            a, b = e.get("cell_median_share_rate"), e.get("rest_median_share_rate")
            nums = (f"share rate {a:.2%} vs {b:.2%}" if a is not None and b is not None else "share rate") + f", n={c['n']}/{c['n_accounts']} accts"
        else:
            nums = f"{f2(e.get('cell_median_ratio'))}x vs {f2(e.get('rest_median_ratio'))}x, n={c['n']}/{c['n_accounts']} accts"
        r = {"src": "SR", "key": f"SR:{c['id']}", "id": c["id"], "field": c["feature"], "level": c["value"],
             "dir": "wins" if sign > 0 else "loses", "metric": c["metric"], "status": c["status"],
             "evidence": f"{nums}, P(dir)={c['P']}, {c['status']} ({c['id']}: \"{c['claim']}\")  [startup-reels-lab/hypotheses.md]"}
        (sr_rules if gated else sr_open).append(r)
    return sc_rules, sr_rules, sr_open, cells

def load_findings():
    """startup-reels-lab FINDINGS.md tables -> {(feature, value_str): (n, accts, median, breakout)} for hypothesis lines."""
    out, feat = {}, None
    for line in open(os.path.join(SR, "FINDINGS.md"), encoding="utf-8"):
        m = re.match(r"^## (\S+)\s*$", line)
        if m: feat = m.group(1); continue
        m = re.match(r"^\| ([^|]+?)\*? \| (\d+) \| (\d+) \| ([\d.]+)x \| (\d+)% \|", line)
        if m and feat: out[(feat, m.group(1).strip())] = (int(m.group(2)), int(m.group(3)), float(m.group(4)), int(m.group(5)))
    return out

# ------------------------------------------------------------------ derivations (each returns {field: (value, source)})
def strip_html(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def luma_grade(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3: h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return ("dark" if y < 60 else "light" if y >= 170 else "natural"), round(y)

def from_scene(path, timeline=None):
    d, src = {}, rel(path)
    t = open(path, encoding="utf-8").read()
    m = re.search(r'id="hook".*?<span class="cap">(.*?)</span>', t, re.S)
    if m: d["first_frame_text"] = (strip_html(m.group(1)), src + " hook .cap")
    m = re.search(r"--bg:\s*(#[0-9A-Fa-f]{3,6})", t)
    if m:
        g, y = luma_grade(m.group(1)); d["grade"] = (g, f"{src} --bg {m.group(1)} (luma {y})")
    shots = None
    if timeline and os.path.exists(timeline):
        tl = json.load(open(timeline, encoding="utf-8"))
        b = [0.0] + [float(x) for x in tl["cuts"]] + [float(tl["dur"])]
        shots, ssrc = [round(b[i + 1] - b[i], 3) for i in range(len(b) - 1)], rel(timeline)
    else:
        m = re.search(r"SEGS\s*=\s*\[(.*?)\];", t, re.S)
        if m:
            fr = [int(x) for x in re.findall(r"\[\s*'[^']+'\s*,\s*(\d+)\s*\]", m.group(1))]
            shots, ssrc = [round(x / 30, 3) for x in fr], src + " SEGS"
        else:
            cm = os.path.join(os.path.dirname(path), "common.mjs")
            c = open(cm, encoding="utf-8").read() if os.path.exists(cm) else ""
            mm = re.search(r"FPS = (\d+), N = (\d+), HOOK = (\d+), CARD = (\d+), NC = (\d+)", c)
            if mm:
                fps, n, hk, cd, nc = map(int, mm.groups())
                fr = [hk] + [cd] * nc + [n - hk - cd * nc]
                shots, ssrc = [round(x / fps, 3) for x in fr], rel(cm) + " HOOK/CARD/NC"
    if shots: d["shots_s"] = (shots, ssrc)
    return d

def from_measured(path):
    m, src = json.load(open(path, encoding="utf-8")), rel(path) + " (extract.py --local)"
    d = {"shot_median_s": (m["shot_median_s"], src), "cuts_first_3s": (m["cuts_first_3s"], src),
         "measured_duration_s": (m["duration_s"], src), "yavg": (m.get("yavg"), src)}
    ss = m.get("soft_share")
    if ss is not None: d["transition"] = ("soft" if ss >= 0.5 else "hard_cut" if ss == 0 else "mixed", f"{src} soft_share {ss}")
    return d

def from_script(path):
    t, src, d = open(path, encoding="utf-8").read(), rel(path), {}
    m = re.search(r"\*\*On-screen text[^*]*\*\*\s*\"([^\"]+)\"", t)
    if m: d["first_frame_text"] = (m.group(1).strip(), src + " hook on-screen text")
    m = re.search(r"^- Caption: \"(.*)\"\s*$", t, re.M)
    if m: d["caption"] = (m.group(1).strip(), src + " caption")
    m = re.search(r"\|\s*Length\s*\|\s*(\d+)-(\d+)s", t)
    if m: d["duration_s"] = ((int(m.group(1)) + int(m.group(2))) / 2, src + " est. length (midpoint)")
    beats = re.findall(r"^\|\s*(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)s(?: \(optional\))?\s*\|", t, re.M)
    if beats:
        d["shots_s"] = ([round(float(b) - float(a), 2) for a, b in beats], src + " planned beats (the edit decides)")
    m = re.search(r"\*\*First frame:\*\*\s*(.*)", t)
    if m: d["face_first_second"] = (bool(re.search(r"face|Kenneth", m.group(1))) or None, src + " first frame")
    if re.search(r"link (lives )?in the pinned comment|link'?s pinned|link pinned", t, re.I):
        d["cta_link"] = ("pinned_comment", src + " CTA")
    return d

def probe(path):
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                              "-of", "json", path], capture_output=True, text=True, timeout=60).stdout
        j = json.loads(out)
    except Exception as e:
        return {"error": str(e)}
    v = [s for s in j.get("streams", []) if s.get("codec_type") == "video"]
    return {"duration_s": round(float(j["format"]["duration"]), 2), "width": v[0]["width"] if v else None,
            "height": v[0]["height"] if v else None, "audio": any(s.get("codec_type") == "audio" for s in j.get("streams", []))}

# ------------------------------------------------------------------ feature assembly
def assemble(spec, do_probe):
    vals, srcs, notes = {}, {}, []
    def put(k, v, s):
        vals[k] = v; srcs[k] = s
    dv = spec.get("derive", {})
    if dv.get("scene_mjs"):
        for k, (v, s) in from_scene(rp(dv["scene_mjs"]), rp(dv["timeline_json"]) if dv.get("timeline_json") else None).items(): put(k, v, s)
    if dv.get("measured_json"):
        for k, (v, s) in from_measured(rp(dv["measured_json"])).items(): put(k, v, s)
    if dv.get("script_md"):
        for k, (v, s) in from_script(rp(dv["script_md"])).items():
            if v is not None: put(k, v, s)
    for k, v in spec.get("labels", {}).items():
        if k in vals and vals[k] != v and k not in ("shots_s",):
            notes.append(f"declared {k}={v!r} overrides derived {vals[k]!r} ({srcs[k]})")
        if k not in vals or vals[k] != v: put(k, v, "declared in spec")
    pr = None
    if spec.get("media") and do_probe:
        mp = rp(spec["media"])
        pr = probe(mp) if os.path.exists(mp) else {"error": "file not found"}
        if "duration_s" in pr: put("duration_s", pr["duration_s"], "ffprobe")
    # derived numbers
    if "first_frame_text" in vals and "first_frame_words" not in spec.get("labels", {}):
        put("first_frame_words", len(vals["first_frame_text"].split()), srcs["first_frame_text"] + " (word count)")
    if "shots_s" in vals and "shot_median_s" not in vals:
        put("shot_median_s", round(st.median(vals["shots_s"]), 2), srcs["shots_s"] + " (median)")
    if "shots_s" in vals and "cuts_first_3s" not in vals:
        b, t = [], 0.0
        for x in vals["shots_s"][:-1]: t += x; b.append(t)
        put("cuts_first_3s", sum(1 for x in b if x < 3.0), srcs["shots_s"])
    if not vals.get("shows_product"): vals["product_first_s"] = None
    return vals, srcs, notes, pr

def sc_features(v, pr):
    cap = (v.get("caption") or "").lower()
    asp = None
    if pr and pr.get("width") and pr.get("height"):
        asp = {(1080, 1920): "9:16", (1080, 1350): "4:5", (1080, 1080): "1:1", (1920, 1080): "16:9"}.get((pr["width"], pr["height"]))
    return {"shows_product": v.get("shows_product"), "format": v.get("format_sc"), "duration": dur_b(v.get("duration_s")),
            "median_shot_length": shot_b(v.get("shot_median_s")), "cuts_in_first_3s": c3_b(v.get("cuts_first_3s")),
            "framing": v.get("framing"), "product_first_appears": pf_b(v.get("product_first_s")), "ui_pace": v.get("ui_pace"),
            "transition": v.get("transition"), "text_style": v.get("text_style"), "text_size": v.get("text_size"),
            "text_place": v.get("text_place"), "first_frame_words": fw_b(v.get("first_frame_words")),
            "font_class": v.get("font_class"), "grade": v.get("grade"), "hook": v.get("hook_sc"), "cta": v.get("cta_sc"),
            "audio_mode": v.get("audio_mode"), "human": v.get("human"), "aspect": asp,
            "caption_share_prompt": bool(SHARE.search(cap)) if cap else None,
            "caption_link_in_bio": ("link in bio" in cap) if cap else None}

def sr_features(v, account_type):
    r = {"account_type": account_type, "hook_type": v.get("hook_type"), "face_in_first_second": v.get("face_first_second"),
         "founder_on_camera": v.get("founder_on_camera"), "format": v.get("format_sr"), "on_screen_text": v.get("on_screen_text"),
         "shows_product_ui": v.get("shows_product"), "cta": v.get("cta_sr"), "trend_audio": v.get("trend_audio"),
         "duration": sr_dur(v.get("duration_s"))}
    r["episodic"] = bool(EP.search(f"{v.get('caption') or ''} {v.get('first_frame_text') or ''}"))
    person = account_type in ("founder_personal", "founder_creator")   # derive() in startup-reels-lab/analyze.py
    for name, key in (("face", "face_in_first_second"), ("dur", "duration"), ("hook", "hook_type")):
        r[("person_" if person else "brand_") + name] = r.get(key)
        r[("brand_" if person else "person_") + name] = None
    fo = r.get("founder_on_camera")
    r["personal_on_cam"] = fo if account_type == "founder_personal" and fo is not None else None
    r["creator_on_cam"] = fo if account_type == "founder_creator" and fo is not None else None
    return r

SCOPE_WORD = {"brand_": "brand/product accounts", "person_": "person-led accounts",
              "personal_on_cam": "founder-personal accounts", "creator_on_cam": "founder-creator accounts"}

def judge(rule, ours, all_rules, shows_product):
    f, lv, ok_val = rule["field"], rule["level"], ours.get(rule["field"])
    def same(a, b): return str(a) == str(b)
    if rule["src"] == "SC" and rule["scope"] == "showcase" and not shows_product:
        return "N/A", "scope: measured on product-showcase posts; this cut shows no product"
    if ok_val is None:
        for pre, word in SCOPE_WORD.items():
            if f.startswith(pre) or f == pre: return "N/A", f"scope: rule is for {word}"
        return "UNKNOWN", f"spec does not carry `{f}`"
    member = same(ok_val, lv)
    if rule["dir"] == "loses":
        return ("FLAG", f"this cut is in the losing cell ({f}={ok_val})") if member else ("PASS", f"{f}={ok_val}")
    if member: return "PASS", f"{f}={ok_val}"
    alts = [r for r in all_rules if r is not rule and r["field"] == f and r["dir"] == "wins" and not r.get("fragile")
            and same(ok_val, r["level"]) and (r.get("metric") == rule.get("metric"))]
    if alts: return "PASS", f"{f}={ok_val} (another gated winner in the same field)"
    if isinstance(ok_val, bool):  # binary field: missing the winner IS the losing side
        return "FLAG", f"this cut is on the losing side ({f}={ok_val})"
    return "MISS", f"winning lever unused: this cut has {f}={ok_val}"

def house(spec, v, pr):
    out, h = [], spec.get("house", {})
    if pr:
        if "error" in pr: out.append(("FLAG", f"media: {pr['error']}"))
        else:
            out.append(("PASS" if (pr["width"], pr["height"]) == (1080, 1920) else "FLAG", f"frame {pr['width']}x{pr['height']} (9:16 1080x1920 wanted)"))
            out.append(("PASS" if pr["audio"] else "FLAG", "audio stream " + ("present" if pr["audio"] else "MISSING")))
    ec = h.get("end_card")
    if ec: out.append(("FLAG" if ec == "url" else "PASS", f"end card: {ec} (Kenneth 2026-10-07: end cards say Link in bio, never the URL)"))
    cl = v.get("cta_link") or h.get("cta_link")
    if cl == "pinned_comment":
        out.append(("FLAG", "CTA sends people to the pinned comment: Instagram comment links are not clickable. "
                            "Say 'link in bio'; bio swap + Story link sticker per episode (attribution/README.md)"))
    elif cl: out.append(("PASS", f"CTA link: {cl}"))
    ft = h.get("footage")
    if ft == "third_party_broadcast":
        out.append(("FLAG", "rights: third-party broadcast footage of real athletes in a brand post (Rights Manager mute/removal "
                            "risk; athlete likeness in a commercial post). A licensed-stock FALLBACK cut exists"))
    elif ft: out.append(("PASS", f"footage: {ft}"))
    for c in h.get("claims", []): out.append(("FLAG", f"claim: {c}"))
    if h.get("ui_speed_max") and h["ui_speed_max"] > 1.2:
        out.append(("FLAG", f"app footage at {h['ui_speed_max']}x (Kenneth 2026-10-07: ~1x, never >1.2x)"))
    for c in h.get("notes", []): out.append(("NOTE", c))
    return out

# ------------------------------------------------------------------ run
ACCOUNT_TYPE = {"altdotego": "founder_led_brand", "kenneth": "founder_personal"}  # own-row typing in startup-reels-lab/analyze.py

def run_spec(spec, rules, do_probe):
    sc_rules, sr_rules, sr_open, cells, findings = rules
    v, srcs, notes, pr = assemble(spec, do_probe)
    at = ACCOUNT_TYPE[spec["account"]]
    scf, srf = sc_features(v, pr), sr_features(v, at)
    shows = bool(v.get("shows_product"))
    res = []
    gated_sc = [r for r in sc_rules if not r["fragile"]]
    for r in gated_sc + sr_rules:
        s, why = judge(r, scf if r["src"] == "SC" else srf, gated_sc if r["src"] == "SC" else sr_rules, shows)
        cav = CAVEATS.get(r["key"]) or CAVEATS.get(r["key"].split("=")[0] if r["src"] == "SR" else "")
        res.append({"tier": "GATED", "status": s, "rule": rule_text(r), "why": why,
                    "evidence": r["evidence"] + (f"  caveat: {cav}" if cav and s != "N/A" else ""), "key": r["key"]})
    hyps = []
    for r in [x for x in sc_rules if x["fragile"]]:
        if r["scope"] == "showcase" and not shows: continue
        s, why = judge(r, scf, [], shows)
        hyps.append({"tier": "HYP", "status": "HYP", "rule": "FRAGILE " + rule_text(r), "why": f"would be {s}: {why}", "evidence": r["evidence"]})
    for r in sr_open:
        val = srf.get(r["field"])
        if val is None or str(val) != str(r["level"]): continue
        hyps.append({"tier": "HYP", "status": "HYP", "rule": "OPEN " + rule_text(r), "why": f"{r['field']}={val}", "evidence": r["evidence"]})
    gated_keys = {(r["field"], str(r["level"])) for r in gated_sc}
    for c in cells:
        f, lv = c["feature"], str(c["level"])
        if (f, lv) in gated_keys or f in ("cohort", "shows_product"): continue
        if c["subset"] == "showcase" and not shows: continue
        if str(scf.get(f)) != lv: continue
        tag = "ANECDOTE n<5" if (c["anecdote"] or c["n"] < 5) else "not gated"
        hyps.append({"tier": "HYP", "status": "HYP", "rule": f"[SC cell] {f} = {lv} ({tag})", "why": "",
                     "evidence": f"{f2(c['median_reach'])}x vs {f2(c['rest_median_reach'])}x, n={c['n']}/{c['accounts']} accts, "
                                 f"P(better)={c['p_better']}, within {f2(c.get('within_x'))}x k={c.get('within_k')}  [showcase-lab/cells.json]"})
    claimed = {(r["field"], str(r["level"])) for r in sr_rules + sr_open}
    for f in ("format", "hook_type", "account_type"):
        val = srf.get(f)
        if val is None or (f, str(val)) in claimed: continue
        hit = findings.get((f, str(val)))
        if hit:
            n, a, med, br = hit
            hyps.append({"tier": "HYP", "status": "HYP", "rule": f"[SR table] {f} = {val} (no claim; {'ANECDOTE n<5' if n < 5 else 'not gated'})",
                         "why": "", "evidence": f"median {med}x own-median, breakout {br}%, n={n}/{a} accts  [startup-reels-lab/FINDINGS.md]"})
    hs = house(spec, v, pr)
    label_row = {k: srf.get(k) for k in ("founder_on_camera", "face_in_first_second", "hook_type", "format", "on_screen_text", "cta", "trend_audio")}
    label_row.update({"hook_text": v.get("first_frame_text"), "shows_product_ui": v.get("shows_product"), "duration_s": v.get("duration_s")})
    return {"id": spec["id"], "title": spec.get("title"), "kind": spec["kind"], "account": spec["account"], "media": spec.get("media"),
            "values": {k: v.get(k) for k in sorted(v)}, "sources": srcs, "notes": notes, "probe": pr, "results": res,
            "hypotheses": hyps, "house": [{"status": s, "check": c} for s, c in hs],
            "altego_label_row": label_row,
            "counts": {s: sum(1 for x in res if x["status"] == s) for s in ("PASS", "FLAG", "MISS", "N/A", "UNKNOWN")}
                      | {"HYP": len(hyps), "HOUSE_FLAG": sum(1 for s, _ in hs if s == "FLAG")}}

def rule_text(r):
    tag = f"[SC]" if r["src"] == "SC" else f"[SR {r['id']}]"
    met = " (share rate)" if r.get("metric") == "share_rate" else ""
    scope = " (product-showcase posts)" if r["src"] == "SC" and r.get("scope") == "showcase" else ""
    return f"{tag} {r['field']} = {r['level']} {r['dir']}{met}{scope}"

def render(o, full=True):
    L = []
    v, c = o["values"], o["counts"]
    head = f"== {o['id']}  [{o['kind']}, @{o['account']}]  {o['media'] or ''}"
    L.append(head)
    pr = o["probe"]
    bits = []
    if pr and "duration_s" in pr: bits.append(f"probe {pr['duration_s']}s {pr['width']}x{pr['height']} audio={'yes' if pr['audio'] else 'NO'}")
    elif v.get("duration_s"): bits.append(f"length {v['duration_s']}s ({o['sources'].get('duration_s')})")
    if v.get("shot_median_s") is not None: bits.append(f"median shot {v['shot_median_s']}s ({o['sources'].get('shot_median_s')})")
    if v.get("first_frame_words") is not None: bits.append(f"frame-1 words {v['first_frame_words']}")
    if v.get("grade"): bits.append(f"grade {v['grade']} ({o['sources'].get('grade')})")
    bits.append("product on screen" if v.get("shows_product") else "no product on screen")
    L.append("   " + " | ".join(bits))
    if v.get("first_frame_text"): L.append(f"   frame 1: \"{v['first_frame_text']}\"")
    for n in o["notes"]: L.append(f"   note: {n}")
    L.append(f"   VERDICT: {c['FLAG']} flag(s), {c['MISS']} miss(es), {c['PASS']} pass, {c['N/A']} n/a, {c['UNKNOWN']} unknown on gated rules | "
             f"{c['HOUSE_FLAG']} house flag(s) | {c['HYP']} hypotheses (never failures)")
    if not full: return "\n".join(L)
    L.append("   GATED (showcase-lab active lessons; startup-reels-lab holding/killed with n>=5 across >=3 accounts)")
    order = {"FLAG": 0, "MISS": 1, "UNKNOWN": 2, "PASS": 3, "N/A": 4}
    for r in sorted(o["results"], key=lambda x: order[x["status"]]):
        L.append(f"   {r['status']:<7} {r['rule']}: {r['why']}")
        if r["status"] != "N/A": L.append(f"           evidence: {r['evidence']}")
    L.append("   HYPOTHESIS (FRAGILE, open, n<5 or un-gated; printed for context, never a failure)")
    for r in o["hypotheses"]:
        L.append(f"   HYP     {r['rule']}{(': ' + r['why']) if r['why'] else ''}")
        L.append(f"           evidence: {r['evidence']}")
    L.append("   HOUSE (Kenneth's standing rules, platform facts, rights; not lab evidence)")
    for h in o["house"]: L.append(f"   {h['status']:<7} {h['check']}")
    return "\n".join(L)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    do_probe, summary, save = "--no-probe" not in sys.argv, "--summary" in sys.argv, "--no-save" not in sys.argv
    files = [a if os.path.isabs(a) or os.path.exists(a) else os.path.join(HERE, a) for a in args] or sorted(glob.glob(os.path.join(HERE, "specs", "*.json")))
    sc_rules, sr_rules, sr_open, cells = load_rules()
    rules = (sc_rules, sr_rules, sr_open, cells, load_findings())
    outs = []
    for fp in files:
        spec = json.load(open(fp, encoding="utf-8"))
        outs.append(run_spec(spec, rules, do_probe))
    n_sc = sum(1 for r in sc_rules if not r["fragile"])
    hdr = (f"PRISM preflight {datetime.date.today()} | gated rules: {n_sc} showcase-lab + {len(sr_rules)} startup-reels-lab | "
           f"{sum(1 for r in sc_rules if r['fragile'])} FRAGILE + {len(sr_open)} open claims print as hypotheses\n"
           "Every rule is borrowed from other accounts (Alt. Ego has 0 posted reels). PASS/FLAG/MISS = agrees/disagrees with that "
           "borrowed evidence, not a prediction for our audience.\n")
    body = "\n\n".join(render(o, full=not summary) for o in outs)
    tab = ["", "SUMMARY", f"{'id':<38} {'acct':<10} {'len':>6} {'FLAG':>4} {'MISS':>4} {'PASS':>4} {'N/A':>4} {'HYP':>4} {'HOUSE':>5}  FLAG rules | MISS rules"]
    for o in outs:
        c, v = o["counts"], o["values"]
        k = lambda st_: ", ".join(r["key"].replace("SC:", "").replace("SR:", "") for r in o["results"] if r["status"] == st_) or "-"
        tab.append(f"{o['id']:<38} {o['account']:<10} {f2(v.get('duration_s')):>6} {c['FLAG']:>4} {c['MISS']:>4} {c['PASS']:>4} {c['N/A']:>4} {c['HYP']:>4} {c['HOUSE_FLAG']:>5}  {k('FLAG')} | {k('MISS')}")
    text = hdr + "\n" + body + "\n" + "\n".join(tab) + "\n"
    print(text)
    if save and not args:
        os.makedirs(os.path.join(HERE, "runs"), exist_ok=True)
        stamp = datetime.date.today().isoformat()
        full = hdr + "\n" + "\n\n".join(render(o, full=True) for o in outs) + "\n" + "\n".join(tab) + "\n"
        open(os.path.join(HERE, "runs", f"{stamp}.txt"), "w", encoding="utf-8").write(full)  # always the full report
        json.dump({"generated": stamp, "generator": "os/altego/preflight/preflight.py", "specs": outs},
                  open(os.path.join(HERE, "runs", f"{stamp}.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"saved runs/{stamp}.txt and runs/{stamp}.json")

if __name__ == "__main__":
    main()
