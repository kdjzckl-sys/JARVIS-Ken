"""One-off patch (ANVIL, 2026-10-13, Reel Studio): per-template RunAsAgent + deliverables.

bin/agents/_runner.ps1 and bin/agents/registry.ps1 are UTF-8 BOM + CRLF. Rules kept:
exact-match-once on every anchor, BOM and CRLF preserved, new text pure ASCII, every
file staged in memory before any is written, a backup of each original beside this
script. Run:  py -I -B os/forge/backups/2026-10-13-reel-studio/patch_runner.py [--apply]
Without --apply it only reports what would change.
"""
import os
import shutil
import sys

BS = chr(92)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
RUNNER = os.path.join(ROOT, "bin", "agents", "_runner.ps1")
REGISTRY = os.path.join(ROOT, "bin", "agents", "registry.ps1")
BOM = b"\xef\xbb\xbf"

RUNNER_OLD = "if ($entry.RunAsAgent) { $claudeArgs += @(\"--agent\", $Agent) }"
RUNNER_NEW = (
    "# A lane can opt in per PROMPT TEMPLATE ($JarvisTemplateRunAsAgent, registry.ps1),\r\n"
    "# because first-match resolution gives every lane of an agent its first entry's flags.\r\n"
    "# Reel Studio (2026-10-13): aston's weekly entry has no RunAsAgent, but its studio lane\r\n"
    "# must run AS aston so .claude/agents/aston.md (voice, no-fabrication) loads.\r\n"
    "$templateRunsAsAgent = $global:JarvisTemplateRunAsAgent -and ($global:JarvisTemplateRunAsAgent -contains $templateName)\r\n"
    "if ($entry.RunAsAgent -or $templateRunsAsAgent) { $claudeArgs += @(\"--agent\", $Agent) }"
)

REG_OLD = ("    'pagani-lane-probe.md' = 'os" + BS + "forge" + BS + "probes" + BS + "pagani-lane-probe.md'\r\n}\r\n")
REG_NEW = (
    "    'pagani-lane-probe.md' = 'os" + BS + "forge" + BS + "probes" + BS + "pagani-lane-probe.md'\r\n"
    "    # Reel Studio concept lanes (2026-10-13, os/forge/reel-studio). The deliverable is\r\n"
    "    # the work-order spec, never a wiki brief: a midas brief in JARVIS/wiki/raw/agents/\r\n"
    "    # would wake the pagani watcher and autoresearch, and both spend. Run only by\r\n"
    "    # os/forge/reel-studio/studio.py, which passes -NoCache -SkipScoring -MaxBudgetUsd.\r\n"
    "    'reel-studio-aston.md' = 'os" + BS + "forge" + BS + "reel-studio" + BS + "work" + BS + "auctus" + BS + "spec.json'\r\n"
    "    'reel-studio-midas.md' = 'os" + BS + "forge" + BS + "reel-studio" + BS + "work" + BS + "altego" + BS + "spec.json'\r\n"
    "}\r\n"
    "\r\n"
    "# --- Per-template RunAsAgent (2026-10-13) ---------------------------------\r\n"
    "# _runner.ps1 passes `--agent <name>` when the entry has RunAsAgent OR the prompt\r\n"
    "# template is listed here. Per template, because an agent's other lanes (aston's\r\n"
    "# Tue/Fri weekly) must keep running exactly as before.\r\n"
    "$global:JarvisTemplateRunAsAgent = @(\r\n"
    "    'reel-studio-aston.md',\r\n"
    "    'reel-studio-midas.md'\r\n"
    ")\r\n"
)


def stage(path, old, new):
    raw = open(path, "rb").read()
    if not raw.startswith(BOM):
        sys.exit("%s: expected a UTF-8 BOM; refusing" % path)
    text = raw[len(BOM):].decode("utf-8")
    if "\r\n" not in text:
        sys.exit("%s: expected CRLF; refusing" % path)
    n = text.count(old)
    if n != 1:
        sys.exit("%s: anchor found %d times (need exactly 1); refusing" % (path, n))
    if not all(ord(c) < 128 for c in new):
        sys.exit("new text for %s is not pure ASCII; refusing" % path)
    return raw, BOM + text.replace(old, new).encode("utf-8")


def main():
    apply = "--apply" in sys.argv
    staged = [(RUNNER,) + stage(RUNNER, RUNNER_OLD, RUNNER_NEW), (REGISTRY,) + stage(REGISTRY, REG_OLD, REG_NEW)]
    for path, old, new in staged:
        print("%s: %d -> %d bytes" % (os.path.relpath(path, ROOT), len(old), len(new)))
    if not apply:
        print("dry run; pass --apply to write")
        return 0
    for path, old, new in staged:
        shutil.copy2(path, os.path.join(HERE, os.path.basename(path) + ".orig"))
    for path, old, new in staged:
        tmp = path + ".tmp-anvil"
        with open(tmp, "wb") as f:
            f.write(new)
        os.replace(tmp, path)
    print("applied; originals in %s" % os.path.relpath(HERE, ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
