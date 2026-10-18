#!/usr/bin/env python3
"""concept.py - stage 2 of the Reel Studio: concept -> spec. Class C (the agent run between
`order` and `accept` is the only model call, and it goes through bin/agents/_runner.ps1).

  order <brand> [--lane L] [--row ID]   write work/<brand>/order.md: the agent's ledger lessons
                                        (verbatim), the held market rules it must NOT apply, the
                                        newest template file (the v2 files when they exist), the
                                        spec + provenance contract, and the self-check command.
  lint <brand>                          the Class C gates on work/<brand>/spec.json, BEFORE any
                                        render: contract, readability, brand, sourcing pre-pass.
                                        The agent runs this itself and fixes until exit 0.
  accept <brand>                        sanitize + validate the agent's spec, give it an id, move
                                        it into queue/<id>/ with provenance.json + meta.json, and
                                        reserve its keyword. exit 0 ok | 2 rejected.

Security (why accept() is strict): the spec is AGENT-AUTHORED and the render stage executes it
in headless Chrome. `image` is refused outright (only the renderer fills it, from imagePrompt;
an agent URL there is a fetch from inside the render). `video` is allowed only as an existing
file under jarvis-reels/public/clips/. Every string is length-capped. Unknown keys are dropped
and reported.
"""
import argparse
import datetime
import glob
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_lib as L  # noqa: E402
import keywords as K    # noqa: E402

TOP_KEYS = {"brand", "template", "hook", "cards", "stat", "quote", "outro", "kicker", "secondsPerCard",
            "music", "caption", "hashtags", "firstComment"}
SCENE_KEYS = {"imagePrompt", "video", "videoStartFrom", "scrim", "hardCut"}
CARD_KEYS = {"text", "sub"} | SCENE_KEYS
STAT_KEYS = {"value", "label", "source"} | SCENE_KEYS
QUOTE_KEYS = {"text", "attribution"} | SCENE_KEYS
CAPS = {"hook": 120, "outro": 240, "kicker": 60, "caption": 2200, "text": 160, "sub": 200, "imagePrompt": 400,
        "value": 24, "label": 160, "source": 160, "attribution": 80, "firstComment": 300}
CLIP_RE = re.compile(r"^clips/[A-Za-z0-9_-]+\.mp4$")
TAG_RE = re.compile(r"^#?[A-Za-z0-9_]{2,40}$")
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def work_dir(brand):
    return os.path.join(L.WORK, brand)


# ------------------------------------------------------------------ sanitize
def _clean_str(v, cap, field, errs):
    if not isinstance(v, str):
        errs.append("%s must be a string" % field)
        return ""
    v = CTRL_RE.sub("", v).strip()
    if len(v) > cap:
        errs.append("%s is %d chars (cap %d)" % (field, len(v), cap))
    return v


def _scene(obj, allowed, where, errs, dropped):
    out = {}
    if not isinstance(obj, dict):
        errs.append("%s must be an object" % where)
        return out
    if "image" in obj:
        errs.append("%s.image is refused: only the renderer fills it from imagePrompt (an agent URL would be fetched inside the render)" % where)
    for k, v in obj.items():
        if k == "image":
            continue
        if k not in allowed:
            dropped.append("%s.%s" % (where, k))
            continue
        if k == "video":
            if not isinstance(v, str) or not CLIP_RE.match(v) or not os.path.isfile(L.P("jarvis-reels", "public", *v.split("/"))):
                errs.append("%s.video must be clips/<name>.mp4 and exist under jarvis-reels/public/clips/" % where)
            else:
                out[k] = v
        elif k == "videoStartFrom":
            if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 3600:
                out[k] = v
            else:
                errs.append("%s.videoStartFrom out of range" % where)
        elif k == "scrim":
            if isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 1:
                out[k] = v
            else:
                errs.append("%s.scrim must be 0-1" % where)
        elif k == "hardCut":
            out[k] = bool(v)
        else:
            out[k] = _clean_str(v, CAPS.get(k, 200), "%s.%s" % (where, k), errs)
            if k == "imagePrompt" and re.search(r"https?://", out[k], re.I):
                errs.append("%s.imagePrompt contains a URL" % where)
    return out


def sanitize(spec, brand):
    errs, dropped = [], []
    if not isinstance(spec, dict):
        return None, ["spec is not a JSON object"], dropped
    out = {}
    for k in spec:
        if k not in TOP_KEYS:
            dropped.append(k)
    if spec.get("brand") != brand:
        errs.append("brand must be %r (got %r)" % (brand, spec.get("brand")))
    out["brand"] = brand
    tmpl = spec.get("template", "points")
    if tmpl not in ("points", "stat", "quote"):
        errs.append("template must be points | stat | quote")
    out["template"] = tmpl
    for k in ("hook", "outro", "caption", "firstComment"):
        out[k] = _clean_str(spec.get(k, ""), CAPS[k], k, errs)
        if not out[k]:
            errs.append("%s is required" % k)
    if out.get("firstComment") and re.search(r"https?://|www\.", out["firstComment"], re.I):
        errs.append("firstComment contains a link (the packet never carries a URL the agent wrote)")
    if spec.get("kicker"):
        out["kicker"] = _clean_str(spec["kicker"], CAPS["kicker"], "kicker", errs)
    cards = spec.get("cards") or []
    if not isinstance(cards, list) or len(cards) > 6:
        errs.append("cards must be a list of at most 6")
        cards = []
    out["cards"] = [_scene(c, CARD_KEYS, "cards[%d]" % i, errs, dropped) for i, c in enumerate(cards)]
    if tmpl == "points" and not out["cards"]:
        errs.append("points needs at least one card")
    for i, c in enumerate(out["cards"]):
        if not c.get("text"):
            errs.append("cards[%d].text is required" % i)
    if spec.get("stat") is not None:
        out["stat"] = _scene(spec["stat"], STAT_KEYS, "stat", errs, dropped)
    if spec.get("quote") is not None:
        out["quote"] = _scene(spec["quote"], QUOTE_KEYS, "quote", errs, dropped)
    if tmpl == "stat" and not (out.get("stat", {}).get("value") and out.get("stat", {}).get("label")):
        errs.append("stat needs stat.value and stat.label")
    if tmpl == "quote" and not out.get("quote", {}).get("text"):
        errs.append("quote needs quote.text")
    spc = spec.get("secondsPerCard")
    if spc is not None:
        if isinstance(spc, (int, float)) and 1.5 <= spc <= 5:
            out["secondsPerCard"] = spc
        else:
            errs.append("secondsPerCard must be 1.5-5")
    music = spec.get("music", "brand")
    if music not in ("brand", "none"):
        errs.append("music must be brand | none")
    out["music"] = music
    tags = spec.get("hashtags") or []
    if not isinstance(tags, list) or len(tags) > 10 or not all(isinstance(t, str) and TAG_RE.match(t) for t in tags):
        errs.append("hashtags must be at most 10 plain #tags")
        tags = []
    out["hashtags"] = ["#" + t.lstrip("#") for t in tags]
    in_caption = [t for t in out["hashtags"] if re.search(re.escape(t) + r"\b", out.get("caption") or "", re.I)]
    if in_caption:
        errs.append("caption repeats hashtags %s: hashtags go in the `hashtags` field only (the packet appends them)" % ", ".join(in_caption))
    return out, errs, dropped


def check_provenance(prov):
    errs = []
    if not isinstance(prov, dict) or not isinstance(prov.get("figures", []), list):
        return ["provenance.json must be {\"figures\": [...]}"]
    for i, e in enumerate(prov.get("figures", [])):
        if not isinstance(e, dict) or not e.get("figure") or e.get("kind") not in ("sourced", "illustrative", "not_a_claim"):
            errs.append("figures[%d] needs figure + kind (sourced | illustrative | not_a_claim)" % i)
        if isinstance(e, dict) and e.get("kind") == "sourced":
            sf = str(e.get("source_file") or "")
            if not sf or ".." in sf.replace("\\", "/").split("/") or os.path.isabs(sf):
                errs.append("figures[%d].source_file must be a repo-relative path" % i)
    return errs


# ------------------------------------------------------------------ order
def held_rules(brand):
    """Market rules the bridge HELD for Kenneth, for this brand's ledgers: the agent must not
    apply them. Read from the extractor (read-only), so the order never drifts from REPORT.md."""
    try:
        r = subprocess.run([sys.executable, "-I", "-B", L.P("bin", "loops", "mkt", "extract.py")],
                           capture_output=True, text=True, timeout=180, cwd=L.P("bin", "loops", "mkt"))
        doc = json.loads(r.stdout)
    except Exception:
        return None
    cfg = L.config()
    ledgers = set(cfg["brands"][brand]["ledgers"])
    out = []
    for c in doc.get("candidates", []):
        if c.get("state") == "held" and (not c.get("targets") or ledgers & set(c.get("targets") or [])) \
                and (c.get("brand") or ("auctus" if c["key"].startswith("arl:") else "altego")) == brand:
            out.append("%s: %s (held: %s)" % (c["key"], c.get("phrase") or "%s=%s %s" % (c["field"], c["level"], c["direction"]),
                                               (c.get("hold") or {}).get("preference", "")))
    return out


def pick_lane(brand, cfg, want=None):
    # A lane the studio may DRAFT for: renderable, or draft-only (Alt. Ego since Kenneth's
    # 2026-10-14 ruling - the copy is drafted and gated here, rendered in os/altego/reels).
    lanes = [k for k, v in cfg["brands"][brand]["lanes"].items() if v.get("studio_renders") or v.get("studio_drafts")]
    if not lanes:
        raise SystemExit("no lane the studio may draft for %s" % brand)
    if want:
        if want not in lanes:
            raise SystemExit("lane %s is not a studio lane for %s (studio lanes: %s)" % (want, brand, ", ".join(lanes)))
        return want
    last = {}
    for m in glob.glob(os.path.join(L.QUEUE, "*", "meta.json")):
        meta = L.read_json(m, {}) or {}
        if meta.get("brand") == brand and meta.get("lane") in lanes:
            last[meta["lane"]] = max(last.get(meta["lane"], ""), meta.get("created", ""))
    return sorted(lanes, key=lambda l: (last.get(l, ""), l))[0]


def read_angle(path):
    """An angle file: Kenneth's chosen angle for this one reel (repo-relative, under
    os/forge/reel-studio/angles/). Its text goes into the order verbatim and outranks the
    template's row choice; it never outranks the hard rules."""
    if not path:
        return None, None
    ap = L.absp(path)
    base = os.path.realpath(os.path.join(L.HERE, "angles"))
    if not os.path.realpath(ap).startswith(base + os.sep) or not os.path.isfile(ap):
        raise SystemExit("angle must be an existing file under os/forge/reel-studio/angles/ (got %s)" % path)
    with open(ap, encoding="utf-8") as f:
        return L.rel(ap), f.read().strip()


def build_order(brand, lane, row, cfg, angle=None):
    b = cfg["brands"][brand]
    tpl = L.first_existing(b["templates"])
    v2 = b["templates"][0]
    reading = [p for p in b.get("concept_reading", []) if os.path.exists(L.absp(p))]
    missing = [p for p in b.get("concept_reading", []) if not os.path.exists(L.absp(p))]
    held = held_rules(brand)
    wd = "os/forge/reel-studio/work/%s" % brand
    lane_rule = b["lanes"][lane]
    agent = b["spec_agent"]
    lines = []
    A = lines.append
    A("# Reel Studio work order: %s / %s lane" % (brand, lane))
    A("")
    A("Written %s by os/forge/reel-studio/concept.py (Class C). You are %s. Concept owner: %s. One reel. Drafting only: never post, never send, never render." % (
        datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), agent, b["concept_agent"]))
    A("")
    A("## Output: exactly two files, nothing else")
    A("")
    A("1. `%s/spec.json` - ONE JSON object matching `jarvis-reels/src/schema.ts` (contract: `.claude/commands/reel.md` step 2), plus ONE studio field, `firstComment`: the comment Kenneth pins under the post, <= 300 characters, no link, restating the CTA with the same keyword and adding no new claim or figure. Overwrite the file if it exists." % wd)
    A("2. `%s/provenance.json` - `{\"figures\": [{\"figure\": \"$10,936\", \"kind\": \"sourced\", \"source_file\": \"bin/newsletter/bodies/11-the-10936.html\", \"shown_as\": \"MBA, Q2 2026\"}]}`. One entry for EVERY number or number word the viewer reads (hook, cards, stat, outro, caption). kind = `sourced` (the repo file must contain the figure, and `shown_as` must appear on the reel or in the caption), `illustrative` (the reel or caption must say ILLUSTRATIVE or example), or `not_a_claim` (a list count or a time of day; give a `note`). No figures: write `{\"figures\": []}`." % wd)
    A("")
    A("Do NOT write anything under `JARVIS/wiki/` (a brief there wakes the pagani watcher and autoresearch, and both spend), do not edit inbox.md, state files, ledgers or the queue, and do not call enqueue.mjs or render.mjs: the studio renders through its own guarded stage.")
    A("")
    A("## Hard rules for this reel")
    A("")
    A("- Hook <= 9 words; every card's text + sub <= 13 words; the caption's first line <= 118 characters (bin/reels/audit.py budgets: 250 wpm, 3.0s intro).")
    A("- Every body scene (each card, or the stat / quote) carries an `imagePrompt`: cinematic, dark, minimal, NO text in the image, NO faces. Never set `image` (refused) or `video` (only existing clips under jarvis-reels/public/clips/).")
    A("- A UNIQUE CTA keyword coined from this reel's own subject, written in the CAPTION as `(//keyword)`. Check it first: `py -I -B os/forge/reel-studio/keywords.py check <keyword>` must exit 0. Never `workflow`.")
    if brand == "altego":
        A("- Hashtags: exactly 4 = 1 tiny + 2 mid + 1 branded, exactly ONE branded tag (#altego), no mass-generic tag (areas/alt-ego/ig-format-spec.md). Name at least one world in the caption or a card: the gate (bin/reels/brand-audit.py WORLDS) matches Astra or `archetype`, Higher-Self or `pathway`, Brotherhood or `House`. Feature names never go in the hook (os/altego/content/2026-10-13-reel-templates-v2.md); the plain word `archetype` meets the check without one.")
        if lane_rule["outro_rule"] == "send_first":
            A("- Outro (meme lane): SEND-FIRST two-verb, the send clause names a relationship, e.g. `Send this to the one who'd notice. Save it for the week you slip.` (ig-format-spec.md).")
        else:
            A("- Outro (d2c lane): a direct CTA to take the free read, e.g. `take the free read. link in bio.` (decisions/2026-10-08-altego-unflinching-and-three-lane-daily.md).")
        A("- Copy register is unflinching: honest and high-status, never aspirational or soft. Faceless (this lane is not the founder lane). Alt. Ego is pre-launch: no user counts, testimonials or outcomes exist.")
    else:
        A("- Hashtags: 3-6, no mass-generic tag (#ai, #marketing, #business are generic). Faceless, dark, finance-native, ultra-concise.")
        A("- Auctus has ZERO clients: no client story, client result, before/after or 'we saved X'. A figure is either a public number whose source file is in this repo (e.g. `bin/newsletter/bodies/`) and whose source is shown on screen (`stat.source`), or arithmetic labelled ILLUSTRATIVE on screen. No source? Write a second-person mechanism claim instead (goals/auctus-content.md HARD CONSTRAINT 1).")
        A("- A call CTA names the only call days: the free 20-minute call, Fridays and Saturdays (Calendly needs 12h notice).")
    A("")
    A("## Your lessons (verbatim from the ledgers; apply as hard constraints within the scope each states)")
    A("")
    A("Precedence: [GT] (our own posts) > [MKT] (other accounts, gated) > judge-taste. A lesson that would require inventing a figure loses to the no-fabrication rule.")
    for led in b["ledgers"]:
        act = L.ledger_active(led)
        A("")
        A("`%s` (%d active):" % (led, len(act)))
        for ln in act:
            A(ln[:900])
    A("")
    A("## Market rules HELD for Kenneth - do NOT apply these")
    A("")
    if held is None:
        A("- (the extractor did not run; treat every [MKT] rule not in your ledger as held)")
    elif not held:
        A("- none for this brand")
    else:
        for h in held:
            A("- " + h[:400])
    A("")
    A("## The concept")
    A("")
    if angle:
        A("### The angle for THIS reel (Kenneth's pick; `%s`)" % angle[0])
        A("")
        A("It outranks the template's row choice and the lane's default hook. It never outranks the hard rules above. Record `\"row\": \"angle\"` in provenance.json.")
        A("")
        A(angle[1])
        A("")
    if tpl:
        A("Template file: `%s`%s. %s" % (tpl, "" if tpl == v2 else " (the v2 file `%s` has not landed; use it instead the moment it exists)" % v2,
                                          ("Use row `%s`." % row) if row else "Pick the ONE row that fits the %s lane and the Remotion templates (points | stat | quote), and record it in provenance.json as `\"row\": \"<row id>\"` (never on screen)." % lane))
    else:
        A("No template file exists yet (looked for: %s). Draft from your ledger and the reading below." % ", ".join(b["templates"]))
    A("")
    A("Budget: this run has a hard dollar ceiling and the first attempt (2026-10-13, midas) spent all of it reading before it wrote anything. This order plus the template file are enough. Aim for about 8 tool calls: read the template, check the keyword, write both files, lint, fix once. Write the files EARLY, then improve them.")
    if reading:
        A("Background, read ONLY if a rule above is unclear (each read costs): " + ", ".join("`%s`" % p for p in reading) + ".")
    if missing:
        A("Not on disk yet (do not wait for them): " + ", ".join("`%s`" % p for p in missing) + ".")
    A("")
    A("## Before you stop")
    A("")
    A("Run `py -I -B os/forge/reel-studio/concept.py lint %s`. Exit 0 = done. On exit 1, fix exactly what it names and run it once more (at most two fixes). Then reply with one line: the hook, the keyword, and the lint result." % brand)
    return "\n".join(lines) + "\n", tpl


def cmd_order(brand, lane, row, angle_path=None, pick_set=None):
    cfg = L.config()
    lane = pick_lane(brand, cfg, lane)
    angle = read_angle(angle_path)
    if pick_set and not re.match(r"^[a-z0-9-]{3,40}$", pick_set):
        raise SystemExit("--set must be 3-40 chars of a-z 0-9 -")
    text, tpl = build_order(brand, lane, row, cfg, angle)
    wd = work_dir(brand)
    os.makedirs(wd, exist_ok=True)
    for f in ("spec.json", "provenance.json"):
        p = os.path.join(wd, f)
        if os.path.exists(p):
            os.remove(p)       # the runner's deliverable check needs a file written DURING the run
    L.write_text(os.path.join(wd, "order.md"), text)
    L.write_json(os.path.join(wd, "order.json"), {"brand": brand, "lane": lane, "row": row, "template_file": tpl,
                                                   "angle": angle[0] if angle else None, "pick_set": pick_set,
                                                   "order_sha": hashlib.sha256(text.encode("utf-8")).hexdigest()[:12],
                                                   "created": datetime.datetime.now().isoformat(timespec="seconds")})
    L.append_event("order", brand=brand, lane=lane, template=tpl)
    print("order: %s / %s lane -> %s (%d chars, template %s)" % (brand, lane, L.rel(os.path.join(wd, "order.md")), len(text), tpl))
    return 0


# ------------------------------------------------------------------ lint + accept
def load_work(brand):
    wd = work_dir(brand)
    spec = L.read_json(os.path.join(wd, "spec.json"))
    prov = L.read_json(os.path.join(wd, "provenance.json"))
    order = L.read_json(os.path.join(wd, "order.json"), {}) or {}
    return wd, spec, prov, order


def lint_spec(brand, spec, prov, order, rid=None):
    import gates as G
    cfg = L.config()
    clean, errs, dropped = sanitize(spec, brand)
    errs += check_provenance(prov if prov is not None else {"figures": "missing"})
    problems = ["contract: " + e for e in errs]
    if clean is None:
        return problems, dropped, None
    meta = {"lane": order.get("lane")}
    d = os.path.join(L.WORK, brand)
    g1, _ = G.g_readability(rid or "lint", clean, d)
    g2 = G.g_motion(rid or "lint", clean, d, None, cfg, spec_only=True)
    g3 = G.g_brand(rid or "lint", clean, d, meta, cfg)
    g4 = G.g_sourcing(rid or "lint", clean, prov or {}, meta, d, cfg, skip_judge=True)
    for g in (g1, g2, g3, g4):
        for c in g["checks"]:
            if not c["pass"]:
                problems.append("%s: %s = %s (rule: %s)" % (g["gate"], c["name"], json.dumps(c["value"], ensure_ascii=True)[:160], c["rule"]))
    return problems, dropped, clean


def cmd_lint(brand):
    wd, spec, prov, order = load_work(brand)
    if spec is None:
        print("lint: no spec at %s" % L.rel(os.path.join(wd, "spec.json")))
        return 1
    problems, dropped, _ = lint_spec(brand, spec, prov, order)
    for x in dropped:
        print("lint: dropped unknown key %s" % x)
    if problems:
        for p in problems:
            print("lint FAIL  " + p)
        return 1
    print("lint: PASS (contract, readability, brand, sourcing pre-pass). The judge and the render run after accept.")
    return 0


def cmd_accept(brand):
    wd, spec, prov, order = load_work(brand)
    if spec is None or prov is None:
        print("accept: REJECTED - the run left no %s" % ("spec.json" if spec is None else "provenance.json"))
        L.append_event("accept", brand=brand, ok=False, why="missing deliverable")
        return 2
    clean, errs, dropped = sanitize(spec, brand)
    errs += check_provenance(prov)
    if errs or clean is None:
        for e in errs:
            print("accept: REJECTED - " + e)
        L.append_event("accept", brand=brand, ok=False, why=errs[:5])
        return 2
    rid = L.reel_id(clean)
    d = L.reel_dir(rid)
    if os.path.exists(d):
        print("accept: %s already in the studio queue; not accepting twice" % rid)
        return 2
    kw = L.extract_keyword(clean.get("caption") or "", "")
    if kw:
        ok, why = K.reserve(kw, rid)
        if not ok:
            print("accept: REJECTED - keyword %s %s" % (kw, why))
            L.append_event("accept", brand=brand, ok=False, why="keyword " + why)
            return 2
    os.makedirs(d)
    first_comment = clean.pop("firstComment", "")   # packet copy, not a render field
    L.write_json(os.path.join(d, "spec.json"), clean)
    L.write_json(os.path.join(d, "provenance.json"), prov)
    meta = {"id": rid, "brand": brand, "lane": order.get("lane"), "template_file": order.get("template_file"),
            "row": order.get("row") or (prov.get("row") if isinstance(prov.get("row"), str) else None), "order_sha": order.get("order_sha"), "agent": L.config()["brands"][brand]["spec_agent"],
            "keyword": kw, "first_comment": first_comment,
            "angle": order.get("angle"), "pick_set": order.get("pick_set"),
            "created": datetime.datetime.now().isoformat(timespec="seconds"), "status": "spec",
            "dropped_keys": dropped}
    L.write_json(os.path.join(d, "meta.json"), meta)
    arch = os.path.join(d, "work")
    os.makedirs(arch, exist_ok=True)
    for f in ("order.md", "order.json", "spec.json", "provenance.json"):
        src = os.path.join(wd, f)
        if os.path.exists(src):
            shutil.move(src, os.path.join(arch, f))
    L.append_event("accept", brand=brand, ok=True, id=rid, keyword=kw)
    for x in dropped:
        print("accept: dropped unknown key %s" % x)
    print(rid)
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["order", "lint", "accept"])
    ap.add_argument("brand", choices=["altego", "auctus"])
    ap.add_argument("--lane")
    ap.add_argument("--row")
    ap.add_argument("--angle")
    ap.add_argument("--set", dest="pick_set")
    a = ap.parse_args()
    if a.cmd == "order":
        return cmd_order(a.brand, a.lane, a.row, a.angle, a.pick_set)
    if a.cmd == "lint":
        return cmd_lint(a.brand)
    return cmd_accept(a.brand)


if __name__ == "__main__":
    sys.exit(main())
