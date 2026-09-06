#!/usr/bin/env python3
"""Template gate for the Primerica lane -- read the message before it goes out 200 times.

Class C. Stdlib only, no model, no keys, no network.

WHY THIS EXISTS
---------------
Kenneth is NOT LICENSED. That is the binding constraint on this lane, and it is
not a style note -- it changes what a message is legally allowed to say.

An unlicensed person may invite someone to look at the business. They may not
solicit, negotiate, or sell insurance, and they may not describe products,
premiums, coverage or returns. Any income or opportunity claim needs the
Income Disclosure Statement with it.

Sending one such message by hand is a mistake. Automating it sends the same
mistake to the whole list before anyone reads the second copy -- which is
exactly what "I don't want to be on top of it" means in practice. So the gate
reads the template once, mechanically, every time, and refuses to queue a batch
it cannot pass.

WHAT IT IS NOT
--------------
Not legal advice, and not a substitute for Primerica's own compliance manual.
Primerica supervises rep communications and its manual is the binding document;
mass messages using the Primerica name generally need home-office approval
before use. This gate cannot check that. It requires an approval reference in
the template's front matter and takes Kenneth's word for it -- the point is
that the field cannot be left empty and forgotten.

EXIT CODES
  0  clean
  1  findings -- do not send
  2  unreadable template

USAGE
  python bin/sop/check_template.py areas/primerica/templates/first-touch.md
  python bin/sop/check_template.py <file> --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ENC = "utf-8-sig"

# Product and solicitation language an unlicensed person must not use.
UNLICENSED_FORBIDDEN = [
    (r"\bterm life\b|\bwhole life\b|\buniversal life\b|\bIUL\b", "names a specific insurance product"),
    (r"\bpremium(s)?\b|\bdeath benefit\b|\bcoverage amount\b|\bpolicy\b", "describes policy mechanics"),
    (r"\bannuit(y|ies)\b|\bmutual fund(s)?\b|\bIRA\b|\b401\s*\(?k\)?\b|\brollover\b",
     "names a securities product -- requires securities registration, not just a life license"),
    (r"\bquote\b|\bapply for\b|\bsign up for coverage\b|\benroll\b", "solicits an application"),
    (r"\bfinancial needs analysis\b|\bFNA\b", "FNA is a licensed activity"),
    (r"\brate(s)? (start|as low as)\b|\$\d+\s*/\s*(mo|month)\b.*\b(cover|polic|insur)",
     "quotes a price for insurance"),
]

# Income / opportunity claims. Allowed only with the IDS attached.
INCOME_CLAIM = [
    (r"\$\s?\d[\d,]*(\s*(k|K))?\b(?!\s*(fee|diagnostic))", "a dollar figure"),
    (r"\b(six|6)[- ]figure", "a six-figure claim"),
    (r"\bfinancial freedom\b|\bquit your job\b|\breplace your income\b|\bpassive income\b",
     "an income-replacement claim"),
    (r"\bmake (money|\$)|\bearn(ing)? (up to|\$)|\bincome potential\b", "an earnings claim"),
    (r"\bunlimited (income|earning)", "an unlimited-earnings claim"),
    (r"\bguarantee(d)?\b", "a guarantee"),
]

# CAN-SPAM: this is commercial email even to people he knows.
REQUIRED = [
    (r"unsubscribe|opt[- ]out|reply\s+stop|don'?t want.*(hear|email)",
     "no opt-out mechanism (CAN-SPAM requires one in every commercial email)"),
]

FRONTMATTER_FIELDS = ["compliance_approval", "approved_on", "audience"]


def parse(path):
    try:
        raw = Path(path).read_text(encoding=ENC)
    except OSError as e:
        sys.exit("cannot read {}: {}".format(path, e))
    fm, body = {}, raw
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                fm[k.strip().lower()] = v.strip()
        body = m.group(2)
    return fm, body, raw


def check(path):
    fm, body, raw = parse(path)
    findings = []
    hay = body.lower()

    for field in FRONTMATTER_FIELDS:
        v = fm.get(field, "")
        # Placeholders are the failure mode here, not empty strings -- a field
        # filled with PENDING reads as done in every skim.
        if not v or re.match(r"^(todo|tbd|none|null|pending|xxx|fill|placeholder|n/?a)\b",
                             v, re.I):
            findings.append({
                "level": "BLOCK", "kind": "frontmatter",
                "what": "`{}` is missing or unset".format(field),
                "why": ("Primerica supervises rep communications and a mass message needs that "
                        "supervision before use. This gate cannot verify it -- it can only "
                        "refuse to let the field be quietly empty.\n"
                        "        FREE TEXT, not a number. All of these are real answers:\n"
                        "          * a home-office submission / tracking id\n"
                        "          * the id of a pre-approved template used verbatim\n"
                        "          * a determination that none is required, naming who "
                        "decided and when --\n"
                        "            'none required for unbranded recruiting msg -- RVP "
                        "<name>, 2026-09-08'\n"
                        "        What is not acceptable is nobody having asked."
                        if field.startswith("compliance")
                        else "Every template must state who it is for and when it was cleared.")})

    for pat, why in UNLICENSED_FORBIDDEN:
        for m in re.finditer(pat, hay, re.I):
            findings.append({"level": "BLOCK", "kind": "unlicensed",
                             "what": "{!r} -- {}".format(m.group(0).strip(), why),
                             "why": "Kenneth is not licensed. This is solicitation, not an invitation."})

    income = []
    for pat, why in INCOME_CLAIM:
        for m in re.finditer(pat, body, re.I):
            income.append("{!r} ({})".format(m.group(0).strip(), why))
    if income:
        has_ids = re.search(r"income disclosure|\bIDS\b", raw, re.I)
        findings.append({
            "level": "WARN" if has_ids else "BLOCK", "kind": "income-claim",
            "what": "; ".join(income[:6]),
            "why": ("IDS is referenced -- confirm the current-year statement is actually attached."
                    if has_ids else
                    "An income or opportunity claim requires the Income Disclosure Statement "
                    "with it. Attach it or cut the claim.")})

    # CAN-SPAM governs "commercial ELECTRONIC MAIL messages." A LinkedIn DM is not
    # one, so the opt-out requirement genuinely does not reach it. What replaces it
    # is LinkedIn's User Agreement, which bans unsolicited commercial messaging and
    # enforces by restricting the account -- a real constraint, just not one a regex
    # can check. Every unlicensed-solicitation check above still runs unchanged:
    # those govern what Kenneth is allowed to SAY, and the channel does not change
    # his license.
    channel = (fm.get("channel") or "email").strip().lower()
    if channel == "email":
        for pat, why in REQUIRED:
            if not re.search(pat, hay, re.I):
                findings.append({"level": "BLOCK", "kind": "can-spam", "what": why,
                                 "why": "Applies to commercial email even when you know the recipient."})
    elif channel == "linkedin":
        limit = 300 if (fm.get("linkedin_form") or "").strip().lower() == "connect" else 1900
        # Measure against a long given name, not a short one. The template that
        # fits for "Sam" and truncates for "Christopher" is the one that ships.
        longest = len(body.strip()) - len("{{first_name}}") + 12
        if longest > limit:
            findings.append({
                "level": "BLOCK", "kind": "length",
                "what": "{} chars with a long first name, over the {}-char limit".format(longest, limit),
                "why": "LinkedIn truncates rather than refusing. A message that ends "
                       "mid-sentence for everyone named Christopher is worse than one "
                       "that was never sent."})
    else:
        findings.append({"level": "BLOCK", "kind": "frontmatter",
                         "what": "unknown `channel`: {!r}".format(channel),
                         "why": "The channel decides which legal regime applies. "
                                "Use `email` or `linkedin`."})

    if not re.search(r"\{\{\s*(first_?name|name)\s*\}\}", raw, re.I):
        findings.append({"level": "WARN", "kind": "personalization",
                         "what": "no {{first_name}} token",
                         "why": "An identical body to 200 people is the pattern consumer Gmail "
                                "flags, and the pattern a friend notices."})

    words = len(re.findall(r"\b\w+\b", body))
    if words > 180:
        findings.append({"level": "WARN", "kind": "length",
                         "what": "{} words".format(words),
                         "why": "A warm first touch that runs long reads as a pitch."})

    return fm, findings


def main():
    ap = argparse.ArgumentParser(description="Gate a Primerica outreach template. Class C.")
    ap.add_argument("template")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    fm, findings = check(a.template)
    blocks = [f for f in findings if f["level"] == "BLOCK"]
    warns = [f for f in findings if f["level"] == "WARN"]

    if a.json:
        print(json.dumps({"template": a.template, "frontmatter": fm,
                          "findings": findings, "blocked": bool(blocks)}, indent=2))
        return 1 if blocks else 0

    print("template : {}".format(a.template))
    print("approval : {}".format(fm.get("compliance_approval") or "(unset)"))
    print("audience : {}".format(fm.get("audience") or "(unset)"))
    print()
    if not findings:
        r = write_receipt(a.template, fm, findings)
        print("CLEAN -- nothing to fix. This does not make it compliance-approved;")
        print("it makes it free of the things a machine can catch.")
        print("receipt: {}".format(r))
        return 0

    for f in blocks:
        print("[BLOCK] {:<14} {}".format(f["kind"], f["what"]))
        print("        {}".format(f["why"]))
    for f in warns:
        print("[warn ] {:<14} {}".format(f["kind"], f["what"]))
        print("        {}".format(f["why"]))

    print()
    if blocks:
        print("{} blocking finding(s). This template does not queue.".format(len(blocks)))
    else:
        r = write_receipt(a.template, fm, findings)
        print("No blockers. {} warning(s) -- your call.".format(len(warns)))
        print("receipt: {}".format(r))
    return 1 if blocks else 0


def write_receipt(path, fm, findings):
    """A clean pass leaves a receipt the instrument can gate on.

    It carries the body hash, so editing the template after clearance invalidates
    it -- otherwise 'we checked that template' silently means 'we checked some
    earlier version of that template'.
    """
    import hashlib
    from datetime import datetime, timezone
    _, body, _ = parse(path)
    r = Path(str(path) + ".cleared.json")
    r.write_text(json.dumps({
        "template": str(path),
        "cleared_at": datetime.now(timezone.utc).isoformat(),
        "body_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
        "compliance_approval": fm.get("compliance_approval"),
        "audience": fm.get("audience"),
        "warnings": [f["what"] for f in findings if f["level"] == "WARN"],
        "_note": "Machine-clean only. Primerica's own approval is the binding one.",
    }, indent=2), encoding="utf-8")
    return r


if __name__ == "__main__":
    sys.exit(main())
