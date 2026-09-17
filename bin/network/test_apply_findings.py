# -*- coding: utf-8 -*-
"""Regression tests for the refusal detector in apply_findings.py.

    py -3 bin/network/test_apply_findings.py

WHY THIS FILE EXISTS. On 2026-09-17 the harvester in `apply_findings.py` read three contact
files that each said, in prose:

    "Do not construct gareth.davies@santander.us"

...and wrote that address into `email:` with `channel_verified: verified`.

**The prohibition was harvested as the data it prohibited.** The cause was precedence inside
`refused()`: `EXONERATE`'s first branch is `not\\s+(a\\s+)?construct`, written for "this is
NOT A CONSTRUCTED address" -- and it also matches the literal imperative "do NOT CONSTRUCT",
which is the most common way a file writes the ban. The exoneration was checked first, so the
sentence exonerated itself.

The consequence was not cosmetic: three fabricated addresses sat in the CRM as cleared send
channels, and the only thing between them and a real email was that nobody sent one that day.

`IMPERATIVE_BAN` now outranks `EXONERATE` in the address's own sentence. The tests below lock
BOTH directions -- the bug, and the eleven-correctly-retrieved-addresses regression that a
too-aggressive refusal would cause.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load():
    spec = importlib.util.spec_from_file_location(
        "apply_findings", os.path.join(HERE, "apply_findings.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# (body, address, expect_refused, label)
CASES = [
    # --- THE BUG. Each of these inverted a real contact file on 2026-09-17.
    ("Do not construct `gareth.davies@santander.us` - pattern-matched is not verified.",
     "gareth.davies@santander.us", True,
     "imperative ban whose own words match EXONERATE's 'not construct' branch"),
    ("Do not construct molly.kramer@santander.us. The one usable address in this "
     "campaign was retrieved verbatim from an SEC filing.",
     "molly.kramer@santander.us", True,
     "imperative ban with an exonerating phrase for a DIFFERENT address nearby"),
    ("Do not construct richard.zobkiw@santander.us.",
     "richard.zobkiw@santander.us", True,
     "bare imperative ban"),
    ("Never email first.last@santander.us - it is a pattern, not an address.",
     "first.last@santander.us", True, "'never email' imperative"),
    ("Do not use hirepirates@shu.edu - it is the employer-facing mailbox, "
     "not a student channel.",
     "hirepirates@shu.edu", True, "'do not use' on a real but wrong-purpose mailbox"),
    ("first.last@santander.us is a guess and must not be used.",
     "first.last@santander.us", True, "explicit fabrication label, no imperative verb"),

    # --- THE REGRESSION GUARD. A too-aggressive refusal throws away real addresses.
    ("His address is ryan.kelley@santander.us, retrieved, not constructed, printed "
     "first-party in four SEC filings.",
     "ryan.kelley@santander.us", False, "retrieved, not constructed"),
    ("Her email is channon@roberts-ryan.com, published in plaintext on the firm page.",
     "channon@roberts-ryan.com", False, "published in plaintext, first-party"),
    ("The address christine.milano@shu.edu was decoded from the page's own mailto, "
     "not constructed.",
     "christine.milano@shu.edu", False, "decoded from a published mailto"),
    ("Do not construct an address from the pattern. Use this one: "
     "areyes@amerivetsecurities.com, which the firm publishes.",
     "areyes@amerivetsecurities.com", False,
     "ban in the PREVIOUS sentence, endorsement in this one -- must not sweep in"),
]


def main():
    mod = load()
    failures = []
    for body, addr, expect, label in CASES:
        got = mod.refused(body, addr)
        ok = got == expect
        if not ok:
            failures.append(label)
        print("  %-5s refused=%-5s expected=%-5s  %s"
              % ("PASS" if ok else "FAIL", got, expect, label))

    print()
    if failures:
        print("  %d FAILURE(S):" % len(failures))
        for f in failures:
            print("    - %s" % f)
        print("\n  A failure in the first block means the harvester will write a forbidden")
        print("  address into `email:` again. A failure in the second means it will discard")
        print("  addresses that were correctly retrieved. Both are release-blocking.")
        return 1
    print("  all %d cases pass." % len(CASES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
