"""hermes_draft.py - stage 4 (agent) of the Reel Studio on the open-weight lane instead of Claude.

Kenneth, 2026-10-13: "use the open source models more and not claude". This drafts the brand's
work order (work/<brand>/order.md) into spec.json + provenance.json through a Hermes profile on an
open-weight model, then runs the same Class C lint the Claude runner's agent runs. Nothing else in
the studio changes: accept, render, the four gates and the packet are the same stages.

The model gets NO tools and NO repo access. It receives the order, the spec contract and the
template file as text and replies with one JSON object; this script writes the two files. That
keeps the agent from touching the repo, and the payload passes through the fleet's egress guard
(jarvis-voice/jarvis_voice/egress_guard.py) first, as every Hermes dispatch does
(decisions/2026-08-23-class-a-third-party-egress.md). On a guard hit this script does NOT
reroute to Claude the way subagent_client does: it exits 3 (deferred) and nothing leaves.

  py -I -B os/forge/reel-studio/hermes_draft.py <brand>

Exit codes: 0 lint PASS (spec + provenance written)   1 lint still failing after the repairs
            2 usage / no order / unparseable reply      3 deferred (guard block, provider down)
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import studio_lib as L  # noqa: E402

PY = [sys.executable, "-I", "-B"]
HERMES_HOME = os.environ.get("HERMES_HOME") or os.path.join(os.environ.get("LOCALAPPDATA", ""), "hermes")
HERMES = os.path.join(HERMES_HOME, "hermes-agent", "venv", "Scripts", "hermes.exe")
MAX_REPAIRS = 2
TIMEOUT_S = 600


def log(msg):
    line = "%s %s" % (datetime.datetime.now().strftime("%H:%M:%S"), msg)
    print(line)
    try:
        with open(os.path.join(HERE, "state", "hermes-draft.log"), "a", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
    except OSError:
        pass


def guard():
    p = L.P("jarvis-voice", "jarvis_voice", "egress_guard.py")
    spec = importlib.util.spec_from_file_location("egress_guard", p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["egress_guard"] = mod   # @dataclass looks its module up in sys.modules
    spec.loader.exec_module(mod)
    return mod


def read(rel):
    with open(L.P(*rel.split("/")), encoding="utf-8-sig") as f:
        return f.read()


def contract():
    """Step 2 of .claude/commands/reel.md: the spec contract, verbatim."""
    t = read(".claude/commands/reel.md")
    a = t.find("2. **Pick the template**")
    b = t.find("3. Save the spec")
    return t[a:b].strip() if a >= 0 and b > a else t


def build_payload(brand, order, template, cfg_lane):
    return "\n".join([
        "You are %s, drafting ONE reel spec for the Reel Studio. You have NO tools in this run: do not call any tool, "
        "do not try to read or write files. Everything you need is below. The work order mentions files and commands; "
        "the studio handles those. Your whole job is the JSON reply." % cfg_lane["spec_agent"],
        "",
        "REPLY FORMAT: exactly one JSON object and nothing else (no prose, no code fence):",
        '{"spec": { ...the spec.json object... }, "provenance": { "row": "<template row id>", "figures": [ ... ] }}',
        "",
        "You cannot open repo files, so do NOT use a `sourced` figure unless the figure AND its source file both appear "
        "verbatim in the template text below. Otherwise write a second-person mechanism claim, or label arithmetic "
        "ILLUSTRATIVE on screen. A reel with no figures at all is fine: provenance figures = [].",
        "",
        "===== WORK ORDER (os/forge/reel-studio/work/%s/order.md) =====" % brand,
        order,
        "",
        "===== SPEC CONTRACT (.claude/commands/reel.md step 2) =====",
        contract(),
        "",
        "===== TEMPLATE FILE (%s) =====" % cfg_lane.get("_template_file"),
        template,
    ])


def call_hermes(profile, provider, model, payload):
    env = dict(os.environ)
    env["HERMES_HOME"] = HERMES_HOME
    # Launched from %TEMP%: Hermes auto-injects AGENTS.md/CLAUDE.md from its cwd, and there is none there.
    proc = subprocess.run([HERMES, "--profile", profile, "--provider", provider, "-m", model, "-z", payload],
                          capture_output=True, text=True, encoding="utf-8", errors="replace",
                          cwd=os.environ.get("TEMP", HERE), env=env, timeout=TIMEOUT_S)
    return proc.returncode, (proc.stdout or "").strip(), (proc.stderr or "").strip()


def parse(text):
    t = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    a, b = t.find("{"), t.rfind("}")
    if a < 0 or b <= a:
        return None
    try:
        obj = json.loads(t[a:b + 1])
    except ValueError:
        return None
    if not isinstance(obj, dict) or not isinstance(obj.get("spec"), dict) or not isinstance(obj.get("provenance"), dict):
        return None
    return obj


def keyword_problems(spec):
    kw = L.extract_keyword(spec.get("caption", ""), spec.get("outro", ""))
    if not kw:
        return ["the caption carries no (//keyword)"]
    rc = subprocess.run(PY + [os.path.join(HERE, "keywords.py"), "check", kw], capture_output=True, text=True)
    return [] if rc.returncode == 0 else ["keyword %r is not unique: %s" % (kw, (rc.stdout + rc.stderr).strip()[:300])]


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("auctus", "altego"):
        print(__doc__)
        return 2
    brand = sys.argv[1]
    cfg = L.config()["brands"][brand]
    lane = cfg.get("open_lane") or {}
    if not lane:
        print("hermes_draft: studio.json brands.%s.open_lane is not set" % brand)
        return 2
    wd = os.path.join(HERE, "work", brand)
    order_json = L.read_json(os.path.join(wd, "order.json"), {}) or {}
    if not os.path.exists(os.path.join(wd, "order.md")):
        print("hermes_draft: no work order; run concept.py order %s first" % brand)
        return 2
    order = read("os/forge/reel-studio/work/%s/order.md" % brand)
    tpl_rel = order_json.get("template_file") or cfg["templates"][0]
    cfg = dict(cfg, _template_file=tpl_rel)
    base = build_payload(brand, order, read(tpl_rel), cfg)

    g = guard()
    feedback = ""
    for attempt in range(MAX_REPAIRS + 1):
        payload = base + (("\n\n===== YOUR PREVIOUS REPLY FAILED; FIX EXACTLY THIS =====\n" + feedback) if feedback else "")
        v = g.scan(payload)
        if not v.ok:
            why = "guard unavailable" if v.degraded else ",".join(sorted(set(v.rules)))
            log("[DEFERRED] egress guard blocked the %s payload (%s); nothing sent, no Claude reroute" % (brand, why))
            return 3
        log("attempt %d: %s/%s via profile %s, %d chars, guard ok%s" % (
            attempt + 1, lane["provider"], lane["model"], lane["profile"], len(payload),
            (" (warn " + ",".join(sorted(set(v.warn_rules))) + ")") if v.warn_rules else ""))
        t0 = datetime.datetime.now()
        try:
            rc, out, err = call_hermes(lane["profile"], lane["provider"], lane["model"], payload)
        except subprocess.TimeoutExpired:
            log("[DEFERRED] hermes timed out after %ds" % TIMEOUT_S)
            return 3
        secs = (datetime.datetime.now() - t0).total_seconds()
        if rc != 0 or not out:
            log("[DEFERRED] hermes exit %d after %.0fs: %s" % (rc, secs, (err or out)[-300:]))
            return 3
        obj = parse(out)
        if obj is None:
            log("reply %.0fs was not the JSON object asked for: %r" % (secs, out[:200]))
            feedback = "Your reply was not a single JSON object of the form {\"spec\": {...}, \"provenance\": {...}}."
            continue
        L.write_json(os.path.join(wd, "spec.json"), obj["spec"])
        L.write_json(os.path.join(wd, "provenance.json"), obj["provenance"])
        probs = keyword_problems(obj["spec"])
        lint = subprocess.run(PY + [os.path.join(HERE, "concept.py"), "lint", brand], capture_output=True, text=True)
        lint_out = (lint.stdout + lint.stderr).strip()
        if lint.returncode == 0 and not probs:
            log("PASS in %.0fs: hook %r | %s" % (secs, obj["spec"].get("hook"), lint_out.splitlines()[-1] if lint_out else ""))
            return 0
        feedback = "\n".join(probs + [lint_out])
        log("attempt %d lint exit %d after %.0fs: %s" % (attempt + 1, lint.returncode, secs, feedback.replace("\n", " | ")[:600]))
    log("FAIL: lint still failing after %d repairs; spec left in work/%s for inspection, nothing accepted" % (MAX_REPAIRS, brand))
    return 1


if __name__ == "__main__":
    sys.exit(main())
