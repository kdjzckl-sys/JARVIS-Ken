#!/usr/bin/env python3
"""pin-audit.py - find every place in the repo that chooses a model, and grade it.

WHY THIS EXISTS. On 2026-08-30 the Routing Council ratified Sonnet 5 and
`routing/apply.ps1` wrote it into `bin/loops/configs/*.loop.json`. Two days later
tokenlab measured 6,565 live calls still on claude-sonnet-4-6 - a generation behind,
on a model that is also MORE expensive than its replacement. The apply pass had not
missed them. It could not SEE them: eight of them were agent seats in
bin/agents/registry.ps1, the rest a watcher script, a voice client, and four PowerShell
parameter defaults - and apply.ps1 only writes loop configs.

A grep by eye missed nine of those. That is the second reason this is a script.

That is the reusable failure, not the $179. A model pin is a perishable fact
(bin/modellab/README.md); a model pin the apply pass cannot see is worse, because it
never even goes stale - it just sits. This script widens the aperture to every file
that can name a model.

WHAT IT GRADES

  BARE ALIAS   - "sonnet" / "opus" / "haiku". CLAUDE.md Sec.8: an alias that shifts
                 under a Class A workload is a silent re-route. Highest severity: the
                 defect is the unpinnedness, independent of what it resolves to today.
  SUPERSEDED   - a pinned id whose newer sibling costs the same or less. A free win;
                 no capability argument exists on the other side.
  UNKNOWN      - an id absent from prices.json. Either a typo, a third-party lane, or
                 a model that was EOL'd (NVIDIA did exactly this to 8 seats on 08-26).
  OK           - pinned to a current, priced id.

It reports; it does not edit. Route changes stage for Kenneth (CLAUDE.md Sec.8/Sec.9).
Exit 1 if anything above OK is found, so it can gate a predeploy or run on cron.

  python bin/tokenlab/pin-audit.py
  python bin/tokenlab/pin-audit.py --quiet     # findings only
"""
import argparse, json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRICES = os.path.join(REPO, "bin", "tokenlab", "prices.json")

# Directories that are never ours to grade: vendored code, virtualenvs, build output,
# and .bak files (a .pre-sonnet5.bak is the RECORD of a migration, not a live pin).
SKIP_DIRS = {"node_modules", ".venv", ".git", "__pycache__", ".next", ".next-dev",
             "dist", "build", "site-packages", "graphify-out", "compass_archive",
             # runtime/ is derived output - a revolver eval's proposed-order.json is a
             # PROPOSAL that was never ratified, not a live route. Grading it would
             # report history as if it were config.
             "runtime"}
SKIP_SUFFIX = (".bak", ".pyc", ".lock", ".map")
SCAN_EXT = (".ps1", ".py", ".mjs", ".js", ".json", ".md", ".cmd")

# Where a model can be named. Deliberately narrow: we want assignments and flags, not
# every prose mention of "sonnet" in a design doc.
PATTERNS = [
    # $Model = "sonnet"  /  $IngestModel = "claude-sonnet-4-6"
    re.compile(r'\$\w*Model\w*\s*=\s*[\'"]([^\'"]+)[\'"]', re.I),
    # "model": "claude-sonnet-5"   (loop configs, agent registries)
    re.compile(r'"(?:model|Model)"\s*:\s*"([^"]+)"'),
    # --model claude-sonnet-5   /  --model $Model
    re.compile(r'--model\s+[\'"]?([A-Za-z0-9._\-/]+)[\'"]?'),
    # model: claude-opus-5   (agent frontmatter)
    re.compile(r'^\s*model:\s*[\'"]?([A-Za-z0-9._\-/]+)[\'"]?\s*$', re.M),
    # THE ONE THAT CATCHES clipping-watcher.ps1. Its pin hides in a conditional:
    #     $IngestModel = if ($env:X) { $env:X } else { "claude-sonnet-4-6" }
    # No pattern anchored to the "=" can see that, and a pin that hides from the audit
    # is the whole failure this script exists for. Matching any quoted claude-* literal
    # closes the class - grade() returns clean for a current priced id, so a correct
    # pin costs nothing by being matched here.
    re.compile(r'[\'"](claude-[A-Za-z0-9._\-]+)[\'"]'),
]
# The net above is deliberately loose, so it must not run on prose. A doc that
# DISCUSSES claude-opus-4-8, or an inbox note quoting a finding, is not a pin - and
# reporting it teaches you to ignore the tool. Markdown is still audited by the
# frontmatter pattern, which is where .claude/agents/*.md actually chooses a model.
PROSE_EXT = (".md",)
# prices.json IS the id catalogue; grading it against itself flags every row it exists
# to define. Same reason pin-audit.py excludes itself.
SELF = ("bin/tokenlab/prices.json", "bin/tokenlab/pin-audit.py")
# NOT a model id. policy.json's "route" is a KEY into routing/catalog.json - a
# deliberate indirection, and grading it against prices.json would flag all 17
# workloads as unknown models. It gets its own check: does the key exist in the
# catalog at all.
ROUTE_KEY = re.compile(r'"route"\s*:\s*"([^"]+)"')

# Files whose model ids belong to another jurisdiction. bin/modellab/fleet.json and
# bin/revolver/ pin THIRD-PARTY ids by design (NVIDIA/Mistral/Gemini free lanes);
# their liveness is bin/modellab/pin-check.ps1's job, not this one's. Piper TTS voices
# are .onnx files that happen to sit behind a `model:` key.
FOREIGN_JURISDICTION = ("bin/modellab/fleet.json", "bin/revolver/", "tts_", "_tts")


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for fn in filenames:
            if fn.endswith(SKIP_SUFFIX) or not fn.endswith(SCAN_EXT):
                continue
            yield os.path.join(dirpath, fn)


# An LLM route lives in one of these trees. Everywhere else, a "model" key is far more
# likely to be an image or video model (Alt. Ego's art manifests pin FLUX on Cloudflare
# by the hundred) - counting those as unknown LLM pins buries the four findings that
# matter under 350 that don't.
LLM_PATHS = ("routing/", "bin/loops/", "bin/modellab/", "bin/revolver/", "bin/agents/",
             ".claude/agents/", "bin/intent/", "bin/crm/", "jarvis-voice/", "config/")


def grade(value, p, relpath=""):
    v = value.strip()
    if v.startswith("$") or v.startswith("{") or not v:
        return None, None                      # a variable, resolved elsewhere
    if v in p["aliases"]["bare"]:
        return "BARE ALIAS", "Sec.8 forbids bare aliases - pin the full id"
    if v in p["superseded"]:
        new = p["superseded"][v]
        old_m, new_m = p["models"].get(v), p["models"][new]
        if old_m:
            delta = ("cheaper" if new_m["in"] < old_m["in"]
                     else "same price" if new_m["in"] == old_m["in"] else "dearer")
            return "SUPERSEDED", "%s is newer and %s ($%g/$%g vs $%g/$%g)" % (
                new, delta, new_m["in"], new_m["out"], old_m["in"], old_m["out"])
        return "SUPERSEDED", "superseded by %s" % new
    if v in p["models"]:
        return None, None
    if v in p.get("unpriced", {}):
        return None, None
    # A stray "claude-*" id is always worth naming - that is what an EOL looks like
    # (NVIDIA 410'd eight seats on 08-26 and it took four days to notice). Anything
    # else only counts inside an LLM-routing tree.
    if v.endswith(".onnx") or v.endswith(".gguf"):
        return None, None                      # a local voice/weights file, not a route
    if re.match(r"^claude[-.]", v, re.I):
        return "UNKNOWN", "claude id not in prices.json - typo or EOL'd pin"
    if any(seg in relpath for seg in FOREIGN_JURISDICTION):
        return None, None                      # modellab's pin-check owns these
    if any(seg in relpath for seg in LLM_PATHS) and ("/" in v or "-" in v):
        return "UNKNOWN", "not in prices.json - third-party lane or EOL'd id"
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true", help="findings only")
    a = ap.parse_args()

    p = json.load(open(PRICES, encoding="utf-8"))
    # Two catalogs, two namespaces. routing/catalog.json holds the Anthropic lanes
    # (opus-5, sonnet-5, ...); bin/revolver/chambers.json holds the free-lane task
    # routes (rev-draft, rev-classify, ...). A key is dangling only if NEITHER
    # defines it - checking one catalog would flag the other's whole namespace.
    routes = set()
    for rel_cat, key in (("routing/catalog.json", "routes"),
                         ("bin/revolver/chambers.json", "routes")):
        try:
            routes |= set(json.load(open(os.path.join(a.root, *rel_cat.split("/")),
                                         encoding="utf-8"))[key])
        except (OSError, KeyError, ValueError):
            pass
    routes = routes or None                    # no catalog at all -> skip the check
    findings, ok_count, files_scanned = [], 0, 0

    for path in walk(a.root):
        rel = os.path.relpath(path, a.root).replace("\\", "/")
        if rel in SELF:
            continue                            # names every alias/id by design
        files_scanned += 1
        try:
            text = open(path, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        if "model" not in text.lower():
            continue
        is_prose = rel.endswith(PROSE_EXT)
        for pat in PATTERNS:
            if is_prose and pat is PATTERNS[-1]:
                continue                        # loose net off in prose; see PROSE_EXT
            for m in pat.finditer(text):
                sev, why = grade(m.group(1), p, rel)
                if sev is None:
                    ok_count += 1
                    continue
                line = text.count("\n", 0, m.start()) + 1
                findings.append((sev, rel, line, m.group(1), why))

        # policy.json's "route" is a key into routing/catalog.json. Grade it as a key:
        # a route naming a lane the catalog does not define resolves to nothing, which
        # is a silent failure of exactly the kind Sec.8 is written to prevent.
        if routes is not None:
            for m in ROUTE_KEY.finditer(text):
                key = m.group(1)
                if key in routes or key.startswith("_"):
                    ok_count += 1
                    continue
                line = text.count("\n", 0, m.start()) + 1
                findings.append(("DANGLING ROUTE", rel, line, key,
                                 "no such key in routing/catalog.json"))

    order = {"BARE ALIAS": 0, "DANGLING ROUTE": 1, "SUPERSEDED": 2, "UNKNOWN": 3}
    # Two patterns can match the same literal (the "model": capture and the loose
    # claude-* net). One line, one finding.
    findings = sorted(set(findings), key=lambda f: (order[f[0]], f[1], f[2]))

    if not a.quiet:
        print("pin-audit: %d files scanned, %d model choices already pinned to a "
              "current priced id" % (files_scanned, ok_count))
        print("prices as of %s\n" % p["as_of"])

    if not findings:
        print("pin-audit: CLEAN - no bare aliases, no superseded pins, no unknown ids.")
        return 0

    width = max(len(f[1]) + len(str(f[2])) + 1 for f in findings)
    cur = None
    for sev, path, line, val, why in findings:
        if sev != cur:
            print("\n%s (%d)" % (sev, sum(1 for f in findings if f[0] == sev)))
            print("-" * (len(sev) + 6))
            cur = sev
        print("  %-*s  %-28s %s" % (width, "%s:%d" % (path, line), val, why))

    print("\n%d finding(s). These STAGE - CLAUDE.md Sec.8: the council stages, "
          "Kenneth ratifies." % len(findings))
    return 1


if __name__ == "__main__":
    sys.exit(main())
