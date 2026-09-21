#!/usr/bin/env python
"""Quote role-file frontmatter values that break strict YAML.

WHY THIS EXISTS (2026-09-21)
----------------------------
A YAML scalar containing a colon-space is a mapping, not a string. So a line like

    location: New York, NY (posting: "excited to work in our New York office")

is not a parse error the author ever sees -- `queue_query.py` and `cv_route.py` both
use a lenient line-splitter and read it fine. But anything reaching for
`yaml.safe_load` gets an exception and, in the usual try/except, silently skips the
whole role.

14 of 116 role files were in that state when this was written, including a 91-scoring
role and the Citi Markets S&T seat. The board looked complete because every tool that
reads it happens to be lenient. This is the same defect class as the JARVIS workflows
bug where an unquoted `: ` in a `description:` field silently unregistered agents.

The fix is mechanical and lossless: wrap the value in double quotes. Run with --write.
"""
import glob
import io
import re
import sys

import yaml

QUOTE = '"'
BACKSLASH = chr(92)


def frontmatter(text):
    return re.match(r"---\n(.*?)\n---\n", text, re.S)


def quote_value(v):
    """Double-quote a scalar, escaping what a double-quoted YAML scalar needs escaped."""
    v = v.replace(BACKSLASH, BACKSLASH * 2)
    v = v.replace(QUOTE, BACKSLASH + QUOTE)
    return QUOTE + v + QUOTE


def repair(fm_text):
    out = []
    for line in fm_text.split("\n"):
        m = re.match(r"^([a-z_]+): (.+)$", line)
        if m:
            key, val = m.group(1), m.group(2)
            already_quoted = val.startswith(QUOTE) or val.startswith("'")
            if ": " in val and not already_quoted:
                out.append("%s: %s" % (key, quote_value(val)))
                continue
        out.append(line)
    return "\n".join(out)


def main():
    write = "--write" in sys.argv
    broken, fixed, unfixed = [], [], []
    for path in sorted(glob.glob("areas/career/roles/*.md")):
        text = io.open(path, encoding="utf-8", errors="replace").read()
        m = frontmatter(text)
        if not m:
            continue
        try:
            yaml.safe_load(m.group(1))
            continue
        except Exception:
            broken.append(path)
        new_fm = repair(m.group(1))
        try:
            parsed = yaml.safe_load(new_fm)
        except Exception as exc:
            unfixed.append((path, str(exc).split("\n")[0]))
            continue
        if not isinstance(parsed, dict):
            unfixed.append((path, "frontmatter did not parse to a mapping"))
            continue
        fixed.append(path)
        if write:
            io.open(path, "w", encoding="utf-8", newline="\n").write(
                text[: m.start(1)] + new_fm + text[m.end(1):])

    verb = "REPAIRED" if write else "repairable (dry run -- pass --write)"
    print("strict-YAML failures: %d" % len(broken))
    print("%s: %d" % (verb, len(fixed)))
    for p in fixed:
        print("  - %s" % p.replace("\\", "/").split("/")[-1])
    if unfixed:
        print("NOT REPAIRED -- needs a human: %d" % len(unfixed))
        for p, why in unfixed:
            print("  - %s  (%s)" % (p.replace("\\", "/").split("/")[-1], why))
    return 1 if unfixed else 0


if __name__ == "__main__":
    sys.exit(main())
