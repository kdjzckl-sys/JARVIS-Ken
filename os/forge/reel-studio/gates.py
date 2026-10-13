#!/usr/bin/env python3
"""gates.py - stage 4 of the Reel Studio: the four gates, judged on EXIT CODES.

  readability  bin/reels/audit.py analyze()        can a viewer read it at 250 wpm?
  motion       bin/reels/motion-audit.py probe()    does the rendered file match its spec and move?
  brand        bin/reels/brand-audit.py analyze()   does it carry the brand + a unique CTA keyword?
  sourcing     Class C provenance pre-pass, THEN    is every figure sourced or labelled?
               bin/loops/gates/eval-gate.ps1 with bin/loops/rubrics/reel-sourcing.rubric.json

The three audits are PRISM's (bin/reels/); they are imported read-only with bytecode off, never
copied, so the gate can never drift from the audit it claims to apply. Their own CLIs print a
corpus report and always exit 0, so the per-reel pass/fail and the exit code live here.

Exit codes:  0 every gate passed (the judge included)
             1 at least one gate failed (gates.json says which check)
             2 usage / unreadable reel / the judge could not run (fail closed)

Usage:
  py -I -B os/forge/reel-studio/gates.py <reel-id> [--skip-judge]   one studio reel -> queue/<id>/gates.json
  py -I -B os/forge/reel-studio/gates.py --survey [--brand auctus]  every cockpit-queue reel, Class C gates only
                                                                    -> state/survey.json + state/quarantine-<brand>.txt
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402
import keywords as K    # noqa: E402

MARKERS_DEFAULT = ["illustrative", "example"]
HARD_FIG = re.compile(
    r"[\$€£]\s?\d"
    r"|\d\s?%|\bpercent\b"
    r"|\b(?:\d[\d,.]*|one|two|three|four|five|six|seven|eight|nine|ten|twelve|fifteen|twenty|thirty|forty|fifty|sixty)"
    r"\s*(?:-\s*)?(?:hours?|hrs?|days?|weeks?|months?|minutes?|mins?)\b", re.I)


def chk(name, ok, value, rule, source):
    return {"name": name, "pass": bool(ok), "value": value, "rule": rule, "source": source}


def gate(name, checks, **extra):
    g = {"gate": name, "pass": all(c["pass"] for c in checks), "checks": checks}
    g.update(extra)
    return g


# ------------------------------------------------------------------ 1. readability
def g_readability(rid, spec, d):
    A = L.audit_module("audit")
    r = A.analyze(rid, spec, {}, d)
    src = "bin/reels/audit.py (ig-format-spec.md; goals/auctus-content.md HARD CONSTRAINT 4)"
    checks = [
        chk("hook_words", r["hook_words"] <= A.HOOK_MAX_WORDS, r["hook_words"], "<= %d words" % A.HOOK_MAX_WORDS, src),
        chk("hook_not_truncated", not r["hook_truncated"], r["hook_words_shown"], "every hook word starts animating before the intro cuts", src),
        chk("readable_250wpm", r["readable"], {"hook_wpm": r["hook_wpm"], "worst_scene_wpm": r["worst_scene_wpm"]}, "hook and every scene <= %d wpm" % A.READ_WPM, src),
        chk("outro_fits", not r["outro_truncated"], r["outro_words"], "outro under the 8s scene cap", src),
        chk("no_capped_scene", r["scenes_capped"] == 0, r["scenes_capped"], "no scene pinned at the 8s cap (text needs cutting)", src),
        chk("above_fold", r["above_fold_ok"], r["above_fold_chars"], "caption line 1 is 1-%d chars" % A.ABOVE_FOLD_MAX, src),
    ]
    return gate("readability", checks, total_seconds=r["total_seconds"]), r


# ------------------------------------------------------------------ 2. motion
def scene_payloads(spec):
    out = []
    for c in spec.get("cards") or []:
        if isinstance(c, dict):
            out.append(c)
    for k in ("stat", "quote"):
        if isinstance(spec.get(k), dict) and spec.get("template") == k:
            out.append(spec[k])
    return out


def ffprobe_streams(mp4):
    try:
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "json", mp4],
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            return None
        return [s.get("codec_type") for s in json.loads(r.stdout or "{}").get("streams", [])]
    except Exception:
        return None


def g_motion(rid, spec, d, expected_seconds, cfg, spec_only=False):
    M = L.audit_module("motion-audit")
    src = "bin/reels/motion-audit.py; goals/auctus-content.md HARD CONSTRAINT 3"
    scenes = scene_payloads(spec)
    bare = [i for i, s in enumerate(scenes) if not (s.get("imagePrompt") or s.get("image") or s.get("video"))]
    checks = [chk("no_bare_gradient_scene", not bare, len(bare), "every body scene carries an imagePrompt or a clip", src)]
    info = {}
    if spec_only:
        return gate("motion", checks, file_checked=False)
    mp4 = os.path.join(d, "reel.mp4")
    if not os.path.exists(mp4):
        checks.append(chk("mp4_exists", False, None, "the render stage produced reel.mp4", "render.ps1"))
        return gate("motion", checks, file_checked=False)
    m = M.probe(mp4)
    if "error" in m:
        checks.append(chk("mp4_readable", False, m["error"], "ffprobe can read it", src))
        return gate("motion", checks, file_checked=True)
    tol = float(cfg["guards"]["duration_tolerance_s"])
    checks.append(chk("duration_matches_spec", expected_seconds is not None and abs(m["duration"] - expected_seconds) <= tol,
                      {"actual": round(m["duration"], 2), "expected": expected_seconds},
                      "mp4 duration within %.1fs of the spec's derived duration (the renderer's own truth test)" % tol,
                      "bin/reels/rerender-nightly.ps1 guard 2"))
    checks.append(chk("vertical_1080x1920", (m["w"], m["h"]) == (1080, 1920), "%dx%d" % (m["w"], m["h"]),
                      "1080x1920 vertical", "jarvis-reels/src/schema.ts WIDTH/HEIGHT"))
    streams = ffprobe_streams(mp4) or []
    want_audio = (spec.get("music") or "brand") != "none"
    checks.append(chk("audio_stream", ("audio" in streams) == want_audio, streams,
                      "an audio stream exactly when music != none", "jarvis-reels AudioBed"))
    sc = M.scene_scores(mp4)
    peak = max((v for _, v in (sc or [])), default=0.0)
    deltas = sum(1 for _, v in (sc or []) if v > M.CUT_DELTA)
    interrupts = sum(1 for _, v in (sc or []) if v > M.CUT_INTERRUPT)
    checks.append(chk("frame_changes", sc is not None and peak > M.CUT_DELTA, round(peak, 3),
                      "peak scene score > %.2f: the picture actually changes (not a frozen frame)" % M.CUT_DELTA, src))
    info = {"interrupts_gt_%.2f" % M.CUT_INTERRUPT: interrupts, "deltas_gt_%.2f" % M.CUT_DELTA: deltas,
            "kbps": round(m["kbps"]), "note": "interrupts are reported, not gated: the renderer's blends score 0.04-0.08 and a hard cut needs a light scrim (video-craft layer)"}
    return gate("motion", checks, file_checked=True, info=info)


# ------------------------------------------------------------------ 3. brand
def g_brand(rid, spec, d, meta, cfg, uses=None):
    B = L.audit_module("brand-audit")
    A = L.audit_module("audit")
    brand = spec.get("brand")
    bc = cfg["brands"][brand]
    lane = (meta or {}).get("lane")
    r = B.analyze(rid, spec, d)
    src_b = "bin/reels/brand-audit.py"
    checks = []
    tags = [str(t).lstrip("#").lower() for t in (spec.get("hashtags") or [])]
    if brand == "altego":
        src = "areas/alt-ego/ig-format-spec.md (hashtag ladder; caption; faceless) via " + src_b
        checks.append(chk("tags_exactly_4", r["tags_exactly_4"], r["n_tags"], "exactly 4 tags (1 tiny + 2 mid + 1 branded)", src))
        checks.append(chk("branded_exactly_1", r["branded_exactly_1"], r["n_branded"], "exactly one branded tag", src))
        checks.append(chk("names_a_world", r["worlds_named"] >= 1, r["worlds"], "names Astra, Higher-Self or Brotherhood", src_b))
        checks.append(chk("no_rejected_register", not r["reject_register"], r["reject_register"], "no gaming/D&D register", src))
        lane_rule = (bc["lanes"].get(lane) or {}).get("outro_rule", "send_first")
        if lane_rule == "send_first":
            checks.append(chk("outro_send_first", r["outro_send_first"], r["outro_kind"], "send-first two-verb outro (meme lane)", src))
            checks.append(chk("outro_names_relationship", r["outro_names_relationship"], spec.get("outro"), "the send clause names a relationship", src))
        elif lane_rule == "free_read":
            ok = "free read" in (spec.get("outro") or "").lower()
            checks.append(chk("outro_free_read", ok, spec.get("outro"), "d2c ends on a direct CTA to take the free read",
                              "decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md"))
    else:
        src = ".claude/commands/reel.md (3-6 hashtags); feedback_content_visual_defaults (faceless)"
        checks.append(chk("tags_3_to_6", bc["tags_min"] <= len(tags) <= bc["tags_max"], len(tags), "3-6 hashtags", src))
        blob = ((spec.get("outro") or "") + " " + (spec.get("caption") or "")).lower()
        if re.search(r"\bcalls?\b", blob):
            ok = bool(re.search(r"\b(fri|friday|fridays|sat|saturday|saturdays)\b", blob))
            checks.append(chk("call_names_fri_sat", ok, None, "a call CTA names Friday or Saturday (the only call days)",
                              "memory feedback_auctus_call_days_fri_sat; os/auctus/content/2026-10-12-marketing-scripts.md"))
    if lane != "founder":
        checks.append(chk("faceless_prompts", not r["face_violations"], r["face_violations"], "no image prompt asks for a face", src_b))
    checks.append(chk("no_mass_generic_tag", not r["mass_generic"], r["mass_generic"], "no mass-generic tag", "bin/reels/audit.py MASS_GENERIC"))
    checks.append(chk("above_fold", r["above_fold_ok"], r["above_fold_chars"], "caption line 1 within %d chars" % A.ABOVE_FOLD_MAX, src_b))
    kw = L.extract_keyword(spec.get("caption") or "", "")
    checks.append(chk("cta_keyword_in_caption", bool(kw), kw, "a //keyword in the CAPTION (the end card shows for 2.4s; the caption persists)",
                      "goals/auctus-content.md HARD CONSTRAINT 2"))
    if kw:
        ok, why = K.check(kw, self_id=rid, uses=uses)
        checks.append(chk("cta_keyword_unique", ok, "%s: %s" % (kw, why), "no other reel, packet or posted row uses it",
                          "os/forge/reel-studio/keywords.py"))
    return gate("brand", checks, keyword=kw, lane=lane)


# ------------------------------------------------------------------ 4. sourcing
def visible_text(spec):
    return " ".join(t for _, t in L.spec_scenes(spec)) + " " + L.caption_body(spec) + " " + L.attributions(spec)


def sourcing_prepass(spec, prov, cfg):
    sc = cfg["sourcing"]
    words = [w for w in sc.get("number_words", [])]
    markers = [m.lower() for m in sc.get("illustrative_markers", MARKERS_DEFAULT)]
    found = []
    for label, text in L.spec_scenes(spec) + [("caption", L.caption_body(spec))]:
        for tok, n in L.figures(text, words):
            found.append({"where": label, "token": tok, "n": n})
    entries = (prov or {}).get("figures") or []
    by_n = {}
    for e in entries:
        for tok, n in L.figures(str(e.get("figure") or ""), words):
            by_n.setdefault(n, e)
        if not L.figures(str(e.get("figure") or ""), words) and e.get("figure"):
            by_n.setdefault(L.norm_figure(str(e["figure"])) or str(e["figure"]).lower(), e)
    vis = visible_text(spec).lower()
    checks = []
    seen = set()
    for f in found:
        if (f["n"], f["where"]) in seen:
            continue
        seen.add((f["n"], f["where"]))
        e = by_n.get(f["n"])
        name = "figure %s in %s" % (f["token"], f["where"])
        if not e:
            checks.append(chk(name, False, None, "every figure has a provenance entry (sourced, illustrative or not_a_claim)",
                              "CLAUDE.md sec.3 rule 10 (no fabrication); goals/auctus-content.md HARD CONSTRAINT 1"))
            continue
        kind = (e.get("kind") or "").lower()
        if kind == "sourced":
            sf = str(e.get("source_file") or "")
            p = os.path.abspath(L.absp(sf)) if sf else ""
            inside = bool(sf) and p.startswith(L.ROOT + os.sep) and os.path.isfile(p) and ".git" not in sf.split("/")
            hit = False
            if inside:
                try:
                    with open(p, encoding="utf-8", errors="replace") as fh:
                        body = L.norm_text_for_figures(fh.read())
                    hit = f["n"] in body or (f["token"].lower() in body.lower())
                except OSError:
                    hit = False
            shown = str(e.get("shown_as") or "").strip().lower()
            shown_ok = bool(shown) and shown in vis
            checks.append(chk(name, inside and hit and shown_ok,
                              {"source_file": sf, "figure_in_file": hit, "shown_as": e.get("shown_as"), "shown_on_reel": shown_ok},
                              "sourced = the cited repo file contains the figure AND the reel shows the source (stat.source, a sub line or the caption)",
                              "goals/auctus-content.md HARD CONSTRAINT 1 (stat.source)"))
        elif kind == "illustrative":
            ok = any(m in vis for m in markers)
            checks.append(chk(name, ok, "illustrative", "labelled on the reel or caption with one of: %s" % ", ".join(markers),
                              "os/auctus/content/2026-10-12-marketing-scripts.md (ILLUSTRATIVE stays on screen)"))
        elif kind == "not_a_claim":
            note = str(e.get("note") or "")
            checks.append(chk(name, len(note) >= 10, note, "not_a_claim needs a reason; the judge decides whether it reads as a claim",
                              "bin/loops/rubrics/reel-sourcing.rubric.json"))
        else:
            checks.append(chk(name, False, kind, "kind must be sourced | illustrative | not_a_claim", "studio contract"))
    if not found:
        checks.append(chk("no_figures", True, 0, "a reel with no figure has nothing to source", "goals/auctus-content.md HARD CONSTRAINT 1 fallback"))
    return checks, found


def judge_artifact(rid, spec, prov, meta):
    st = spec.get("stat") or {}
    q = spec.get("quote") or {}
    lines = ["# Reel copy for a sourcing check", "",
             "brand: %s | template: %s | lane: %s | reel: %s" % (spec.get("brand"), spec.get("template"), (meta or {}).get("lane"), rid), ""]
    for label, text in L.spec_scenes(spec):
        if text:
            lines.append("%s: %s" % (label.upper(), text))
    if isinstance(st, dict) and st.get("source"):
        lines.append("STAT.SOURCE (shown on screen): %s" % st["source"])
    if isinstance(q, dict) and q.get("attribution"):
        lines.append("QUOTE.ATTRIBUTION: %s" % q["attribution"])
    lines += ["", "CAPTION:", spec.get("caption") or "", "",
              "PROVENANCE the author declared for each figure (machine-checked before you: every 'sourced' file was opened and contains the figure):"]
    for e in (prov or {}).get("figures") or []:
        lines.append("- %s | %s | %s | %s" % (e.get("figure"), e.get("kind"), e.get("source_file") or "-", e.get("note") or e.get("shown_as") or ""))
    if not (prov or {}).get("figures"):
        lines.append("- (none declared)")
    return "\n".join(lines) + "\n"


def resolve_model(workload):
    """The judge model comes from the ratified routing table, never a hardcoded alias."""
    ps = L.P("routing", "resolve.ps1")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps, "-Workload", workload],
                           capture_output=True, text=True, timeout=120)
        if r.returncode != 0:
            return None
        m = re.search(r"\{.*\}", r.stdout or "", re.S)
        return json.loads(m.group(0)).get("model") if m else None
    except Exception:
        return None


def run_judge(d, rid, spec, prov, meta, cfg):
    art = os.path.join(d, "sourcing-artifact.md")
    L.write_text(art, judge_artifact(rid, spec, prov, meta), bom=True)   # eval-gate.ps1 is PS 5.1
    model = resolve_model(cfg["sourcing"]["judge_workload"])
    if not model or not model.startswith("claude-"):
        return {"ran": False, "exit": None, "error": "routing/resolve.ps1 gave no full model id for %s" % cfg["sourcing"]["judge_workload"]}
    gate_ps = L.P("bin", "loops", "gates", "eval-gate.ps1")
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", gate_ps,
                            "-Artifact", art, "-Rubric", L.absp(cfg["sourcing"]["judge_rubric"]),
                            "-Model", model, "-Agent", "reel-studio-judge"],
                           capture_output=True, text=True, timeout=600, cwd=L.ROOT)
    except Exception as ex:
        return {"ran": False, "exit": None, "error": "eval-gate did not run: %s" % ex, "model": model}
    out = (r.stdout or "").strip().splitlines()
    verdict = next((ln for ln in reversed(out) if ln.startswith("eval-gate:")), (out[-1] if out else ""))
    return {"ran": True, "exit": r.returncode, "model": model, "verdict": verdict[:600]}


def g_sourcing(rid, spec, prov, meta, d, cfg, skip_judge=False):
    checks, found = sourcing_prepass(spec, prov, cfg)
    pre_ok = all(c["pass"] for c in checks)
    judge = None
    if not pre_ok:
        judge = {"ran": False, "reason": "pre-pass failed; judge not called (saved one model call)"}
    elif skip_judge:
        judge = {"ran": False, "reason": "--skip-judge"}
    else:
        judge = run_judge(d, rid, spec, prov, meta, cfg)
    if judge.get("ran"):
        checks.append(chk("judge_sourcing", judge["exit"] == 0, judge.get("verdict"),
                          "eval-gate.ps1 exit 0 on the sourcing rubric (floor 50)", cfg["sourcing"]["judge_rubric"]))
    elif pre_ok and not skip_judge:
        checks.append(chk("judge_sourcing", False, judge.get("error"), "the judge must run; fail closed", "eval-gate.ps1"))
    g = gate("sourcing", checks, figures=len(found), judge=judge)
    if skip_judge and pre_ok:
        g["pass"] = False
        g["prepass_only"] = True
    return g


# ------------------------------------------------------------------ one reel
def run_one(rid, skip_judge=False):
    cfg = L.config()
    d = L.reel_dir(rid)
    spec = L.read_json(os.path.join(d, "spec.json"))
    if not spec:
        print("gates: no spec.json for %s" % rid)
        return 2
    prov = L.read_json(os.path.join(d, "provenance.json"), {}) or {}
    meta = L.read_json(os.path.join(d, "meta.json"), {}) or {}
    if meta.get("first_comment"):
        spec = dict(spec, firstComment=meta["first_comment"])   # gated as published copy
    uses = K.corpus()
    g1, row = g_readability(rid, spec, d)
    g2 = g_motion(rid, spec, d, row["total_seconds"], cfg)
    g3 = g_brand(rid, spec, d, meta, cfg, uses=uses)
    g4 = g_sourcing(rid, spec, prov, meta, d, cfg, skip_judge=skip_judge)
    gates = [g1, g2, g3, g4]
    res = {"id": rid, "at": datetime.datetime.now().isoformat(timespec="seconds"), "pass": all(g["pass"] for g in gates),
           "gates": gates}
    L.write_json(os.path.join(d, "gates.json"), res)
    j = g4.get("judge") or {}
    # exit 2 = the judge could not RUN (routing, CLI, network). That is infrastructure, not
    # a verdict on the reel, so the reel stays `rendered` and the next run retries it.
    rc = 2 if (not skip_judge and not res["pass"] and not j.get("ran") and j.get("error")) else (0 if res["pass"] else 1)
    if meta and meta.get("status") in ("rendered", "gated", "gate_failed"):
        meta["status"] = {0: "gated", 1: "gate_failed", 2: "rendered"}[rc]
        meta["gates_at"] = res["at"]
        L.write_json(os.path.join(d, "meta.json"), meta)
    for g in gates:
        bad = [c["name"] for c in g["checks"] if not c["pass"]]
        print("gate %-11s %s%s" % (g["gate"], "PASS" if g["pass"] else "FAIL", ("  failed: " + ", ".join(bad)) if bad else (" (pre-pass only)" if g.get("prepass_only") else "")))
    L.append_event("gates", id=rid, passed=res["pass"], failed=[g["gate"] for g in gates if not g["pass"]], exit=rc)
    return rc


# ------------------------------------------------------------------ survey (Class C only)
def survey(brands):
    cfg = L.config()
    uses = K.corpus()
    rows = []
    for rid in sorted(os.listdir(L.REELS_QUEUE)):
        d = os.path.join(L.REELS_QUEUE, rid)
        spec = L.read_json(os.path.join(d, "spec.json"))
        if not spec or spec.get("brand") not in brands:
            continue
        status = (L.read_json(os.path.join(d, "status.json"), {}) or {}).get("status")
        g1, _ = g_readability(rid, spec, d)
        g2 = g_motion(rid, spec, d, None, cfg, spec_only=True)
        g3 = g_brand(rid, spec, d, {}, cfg, uses=uses)
        g4 = g_sourcing(rid, spec, {}, {}, d, cfg, skip_judge=True)
        unsourced = [c for c in g4["checks"] if c["name"].startswith("figure") and not c["pass"]]
        kwc = {c["name"]: c for c in g3["checks"]}
        # The HARD class (the 2026-08-25 audit's definition): a dollar, percent or time figure
        # with no stat.source and no illustrative label. Number-word details ("seven
        # deliveries running") are counted apart: invented specifics, but a softer class.
        vis = visible_text(spec)
        st = spec.get("stat") if isinstance(spec.get("stat"), dict) else {}
        labelled = any(m in vis.lower() for m in cfg["sourcing"]["illustrative_markers"])
        hard = bool(HARD_FIG.search(vis)) and not (st or {}).get("source") and not labelled
        rows.append({"id": rid, "brand": spec["brand"], "status": status,
                     "readability": g1["pass"], "motion_spec": g2["pass"], "brand_gate": g3["pass"],
                     "sourcing_prepass": not unsourced, "unsourced_figures": [c["name"] for c in unsourced][:6],
                     "hard_fabrication": hard,
                     "keyword_ok": kwc.get("cta_keyword_unique", {"pass": False})["pass"],
                     "keyword": g3.get("keyword")})
    os.makedirs(L.STATE, exist_ok=True)
    L.write_json(os.path.join(L.STATE, "survey.json"), {"at": datetime.datetime.now().isoformat(timespec="seconds"), "rows": rows})
    for b in brands:
        bs = [r for r in rows if r["brand"] == b]
        if not bs:
            continue
        n = len(bs)
        allc = sum(1 for r in bs if r["readability"] and r["motion_spec"] and r["brand_gate"] and r["sourcing_prepass"])
        fab = [r for r in bs if not r["sourcing_prepass"]]
        hardf = [r for r in bs if r["hard_fabrication"]]
        kwbad = [r for r in bs if not r["keyword_ok"]]
        live = [r for r in bs if r["status"] in ("rendered", "approved")]
        pr = lambda rs: sum(1 for r in rs if r["status"] in ("rendered", "approved"))  # noqa: E731
        print("%s: %d reels | readability %d | motion(spec) %d | brand %d | sourcing pre-pass %d | ALL Class C gates %d"
              % (b.upper(), n, sum(r["readability"] for r in bs), sum(r["motion_spec"] for r in bs),
                 sum(r["brand_gate"] for r in bs), sum(r["sourcing_prepass"] for r in bs), allc))
        print("  unsourced $/%%/time figure (no stat.source, no illustrative label): %d (%d posting-ready)"
              % (len(hardf), pr(hardf)))
        print("  any figure without provenance (incl. number words, list counts): %d (%d posting-ready)" % (len(fab), pr(fab)))
        print("  shared or missing CTA keyword: %d (%d posting-ready)" % (len(kwbad), pr(kwbad)))
        q = sorted({r["id"] for r in live if r["hard_fabrication"] or (not r["keyword_ok"])})
        qp = os.path.join(L.STATE, "quarantine-%s.txt" % b)
        L.write_text(qp, "".join(x + "\n" for x in q))
        print("  quarantine list (posting-ready AND an unsourced $/%%/time figure or a non-unique keyword): %d -> %s" % (len(q), L.rel(qp)))
    return 0


def hard_check(ids):
    """goals/auctus-content.md HARD CONSTRAINTS 1 and 2, per cockpit-queue reel, for
    bin/loops/gates/content-drop.ps1. Prints one JSON object {id: {clean, why}}; exit 0
    when it ran (the verdicts are in the JSON), 2 when it could not read the queue.
      1 = no $/%/time figure in the visible copy without stat.source or an illustrative label
      2 = a //keyword in the CAPTION that no other reel, packet or posted row uses
    Same definitions as the survey and the studio's own gates; one implementation."""
    if not os.path.isdir(L.REELS_QUEUE):
        print(json.dumps({"error": "no queue at %s" % L.rel(L.REELS_QUEUE)}))
        return 2
    cfg = L.config()
    uses = K.corpus()
    out = {}
    for rid in ids:
        spec = L.read_json(os.path.join(L.REELS_QUEUE, rid, "spec.json")) if L.safe_id(rid) else None
        if not spec:
            out[rid] = {"clean": False, "why": ["no readable spec.json"]}
            continue
        why = []
        vis = visible_text(spec)
        st = spec.get("stat") if isinstance(spec.get("stat"), dict) else {}
        labelled = any(m in vis.lower() for m in cfg["sourcing"]["illustrative_markers"])
        if HARD_FIG.search(vis) and not (st or {}).get("source") and not labelled:
            why.append("C1 unsourced $/%%/time figure: %s" % HARD_FIG.search(vis).group(0))
        kw = L.extract_keyword(spec.get("caption") or "", "")
        if not kw:
            why.append("C2 no //keyword in the caption")
        else:
            ok, msg = K.check(kw, self_id=rid, uses=uses)
            if not ok:
                why.append("C2 keyword %s %s" % (kw, msg[:80]))
        out[rid] = {"clean": not why, "why": why}
    print(json.dumps(out, ensure_ascii=True))
    return 0


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--hard":
        return hard_check(sys.argv[2:])
    ap = argparse.ArgumentParser()
    ap.add_argument("id", nargs="?")
    ap.add_argument("--skip-judge", action="store_true")
    ap.add_argument("--survey", action="store_true")
    ap.add_argument("--brand", action="append")
    a = ap.parse_args()
    if a.survey:
        return survey(a.brand or ["auctus", "altego"])
    if not a.id or not L.safe_id(a.id):
        print(__doc__)
        return 2
    return run_one(a.id, skip_judge=a.skip_judge)


if __name__ == "__main__":
    sys.exit(main())
