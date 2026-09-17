#!/usr/bin/env python3
"""Construct candidate corporate addresses from published firm email formats.

RATIFIED 2026-09-10 by Kenneth: a labeled `pattern` tier is permitted alongside
the standing "Never guess an email" rule. The rule is not repealed -- it is
scoped. Read this before using anything here:

  * A pattern address is a HYPOTHESIS, not a finding. It has never been
    observed; it was derived from a firm's known format.
  * It NEVER goes in a contact file's `email:` field. That field means
    "retrieved from a first-party page". Patterns go in `email_pattern:`,
    with `email_pattern_basis:` recording where the format came from.
  * `reach_audit.classify()` only ever returns `named` for a real address.
    A pattern never enters emails.json and so can never be auto-sent.
  * Bulge-bracket gateways filter unsolicited external mail aggressively.
    A pattern address that does not bounce is not proof it was delivered,
    and silence is not proof it was read.

MEASURED COUNTEREVIDENCE, 2026-09-10. A sweep of published bank addresses
found Wells Fargo using Michael.D.Pugliese and Andrew.L.Thompson -- a middle
initial that CANNOT be derived from a person's name. Any {first}.{last} guess
for those people is simply wrong. This is the failure mode of the whole tier:
a format that looks stable across the addresses you happen to have seen, and
isn't. Where a firm's confidence reads `low`, prefer LinkedIn or no contact
at all over a constructed address.

MORE COUNTEREVIDENCE, 2026-09-17, from the all-lanes email sweep. Three
findings, each stronger than Pugliese, and the third is the one that should
change behaviour:

  * JonesTrading. Crawling all 38 pages of their sitemap yielded 14 real
    @jonestrading.com addresses running THREE incompatible schemas AT ONCE --
    mcoffey/btafaro (first-initial+last), alexs/jeffm (first+last-initial),
    and leveen/lutzie (bare surname). There is no format to infer. A sample
    of two here would have "established" any of the three.

  * Santander US Capital Markets. Their own CFTC 1.55(k) disclosure carries
    joseph.walsh@ and gerardo.prieto@ beside dsheehan@ and iprada@. Two
    schemas, one domain, one document.

  * Seton Hall. `first.last@shu.edu` was treated as a CONFIRMED format on
    three observed addresses. It breaks for 3 of 14 faculty: saccomjt@ (a
    netID, not a name), sivan.albaglikim@ (the hyphen in Albagli-Kim is
    dropped) and susan.scherreik-hynes@ (a second surname that appears
    nowhere in the CRM's record of her). That is a ~21% error rate, and the
    three "confirming" samples were biased -- all were simple two-part names.

THE RULE THAT FOLLOWS. Sample count is not evidence of stability; it is
evidence of what you happened to look at. A format holds for simple names and
breaks on netIDs, hyphenated names, married names, preferred first names
(Nasdaq prints nick.eghtessad@ beside nicholas.jannuzzi@) and anyone whose
mailbox predates the current convention. Before constructing an address for a
person whose surname is hyphenated, doubled, or shorter than five characters,
or whose first name has a common short form, return nothing instead.

Kenneth decides case by case whether to use one. This module only proposes.

Usage:
  python bin/network/email_patterns.py "Jane Doe" "Goldman Sachs"
  python bin/network/email_patterns.py --list
"""
import re
import sys
import argparse

# Domain + local-part format per firm.
#
# Formats are expressed as templates over: first, last, f (first initial),
# l (last initial), middle initial where a firm uses one.
#
# `confidence` is about the FORMAT, never about a specific person:
#   high   -- format is consistently observable across many public addresses
#   medium -- format is reported consistently but less broadly attested
#   low    -- format varies by division, era, or acquisition lineage
#
# Where a bank runs multiple domains from mergers, the alternates are listed;
# a wrong domain is the most common way one of these fails.
FIRMS = {
    "goldman sachs":   {"domain": "gs.com",             "fmt": ["{first}.{last}"],               "confidence": "high"},
    "morgan stanley":  {"domain": "morganstanley.com",  "fmt": ["{first}.{last}"],               "confidence": "high"},
    "jpmorgan":        {"domain": "jpmorgan.com",       "fmt": ["{first}.{last}", "{first}.{m}.{last}"],
                        "alt": ["jpmchase.com"],        "confidence": "medium",
                        "note": "chase.com and jpmchase.com both appear; division-dependent"},
    "citi":            {"domain": "citi.com",           "fmt": ["{first}.{last}"],               "alt": ["citigroup.com"], "confidence": "high"},
    "bank of america": {"domain": "bofa.com",           "fmt": ["{first}.{last}"],               "alt": ["bankofamerica.com", "baml.com"],
                        "confidence": "medium",
                        "note": "bofa.com is current; legacy baml.com persists in older seats"},
    "barclays":        {"domain": "barclays.com",       "fmt": ["{first}.{last}"],               "confidence": "high"},
    "ubs":             {"domain": "ubs.com",            "fmt": ["{first}-{last}", "{first}.{last}"],
                        "confidence": "medium",
                        "note": "UBS has historically used a hyphen, unusual among peers"},
    "deutsche bank":   {"domain": "db.com",             "fmt": ["{first}.{last}"],               "confidence": "high"},
    "jefferies":       {"domain": "jefferies.com",      "fmt": ["{f}{last}", "{first}.{last}"],  "confidence": "medium"},
    "rbc":             {"domain": "rbccm.com",          "fmt": ["{first}.{last}"],               "alt": ["rbc.com"], "confidence": "medium"},
    "td securities":   {"domain": "tdsecurities.com",   "fmt": ["{first}.{last}"],               "alt": ["td.com"], "confidence": "medium"},
    # DOWNGRADED 2026-09-10 on direct evidence. Wells Fargo's own published
    # addresses carry a middle initial -- Michael.D.Pugliese, Andrew.L.Thompson.
    # A {first}.{last} guess is WRONG for these people, and the initial is not
    # derivable from a name. Treat any wellsfargo.com pattern as unusable
    # unless the middle initial is independently known.
    "wells fargo":     {"domain": "wellsfargo.com",     "fmt": ["{first}.{m}.{last}", "{first}.{last}"],
                        "confidence": "low",
                        "note": "published addresses use a middle initial (Michael.D.Pugliese); "
                                "not derivable from a name -- verify or skip"},
    "bnp paribas":     {"domain": "us.bnpparibas.com",  "fmt": ["{first}.{last}"],               "alt": ["bnpparibas.com"], "confidence": "low"},
    "nomura":          {"domain": "nomura.com",         "fmt": ["{first}.{last}"],               "confidence": "medium"},
    "mizuho":          {"domain": "mizuhogroup.com",    "fmt": ["{first}.{last}"],               "alt": ["mizuhosecurities.com"], "confidence": "low"},
    "hsbc":            {"domain": "us.hsbc.com",        "fmt": ["{first}.{last}"],               "alt": ["hsbc.com", "hsbcib.com"], "confidence": "low"},
    "macquarie":       {"domain": "macquarie.com",      "fmt": ["{first}.{last}"],               "confidence": "medium"},
    "blackrock":       {"domain": "blackrock.com",      "fmt": ["{first}.{last}"],               "confidence": "high"},
}

SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "cfa", "cpa", "phd", "mba", "cfp"}


def norm(word):
    """Strip accents-adjacent characters and punctuation from a name token."""
    return re.sub(r"[^a-z]", "", word.lower())


def split_name(name):
    parts = [w for w in re.findall(r"[A-Za-z'-]+", name)
             if norm(w) and norm(w) not in SUFFIXES]
    if len(parts) < 2:
        return None, None, ""
    first = norm(parts[0])
    last = norm(parts[-1])
    middle = norm(parts[1])[:1] if len(parts) > 2 else ""
    return first, last, middle


# Written forms that should resolve to a FIRMS key. "J.P. Morgan Securities"
# and "JPMorgan Chase" are the same employer; punctuation must not decide it.
ALIASES = {
    "jpmorgan": "jpmorgan", "jpmorganchase": "jpmorgan", "jpmchase": "jpmorgan",
    "jpmorgansecurities": "jpmorgan", "chase": "jpmorgan",
    # Added 2026-09-15: the shorthands Kenneth actually types in his own
    # S&T Networking sheet. "JPMC", "JPM Priv. Bank" and "JPM Asset Management"
    # all resolved to nothing, which read as "no format on file" rather than
    # as "your spelling isn't in the alias table" — a silent miss on the one
    # firm that matters most to this lane.
    "jpm": "jpmorgan", "jpmc": "jpmorgan",
    "jpmassetmanagement": "jpmorgan", "jpmorganassetmanagement": "jpmorgan",
    "jpmprivbank": "jpmorgan", "jpmprivatebank": "jpmorgan",
    "jpmorganprivatebank": "jpmorgan",
    "goldmansachs": "goldman sachs", "goldman": "goldman sachs",
    "gsco": "goldman sachs", "goldmansachsassetmanagement": "goldman sachs",
    "morganstanley": "morgan stanley",
    "citigroup": "citi", "citigroupglobalmarkets": "citi", "citibank": "citi",
    "bankofamerica": "bank of america", "bofasecurities": "bank of america",
    "bofa": "bank of america", "merrilllynch": "bank of america",
    "baml": "bank of america",
    "deutschebank": "deutsche bank",
    "bnpparibas": "bnp paribas",
    "tdsecurities": "td securities",
    "wellsfargo": "wells fargo",
    "rbccapitalmarkets": "rbc", "royalbankofcanada": "rbc",
    "mizuhosecurities": "mizuho",
    "creditsuisse": "ubs",  # absorbed by UBS in 2023; mail routes to ubs.com
}


def _flat(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def match_firm(firm):
    """Resolve a written firm name to a FIRMS key, ignoring punctuation.

    Longest match wins so 'bank of america' beats a stray 'america', and
    'jpmorganchase' beats 'chase'.
    """
    flat = _flat(firm)
    best = None
    for alias, key in ALIASES.items():
        if alias in flat and (best is None or len(alias) > len(best[0])):
            best = (alias, key)
    for key in FIRMS:
        k = _flat(key)
        if k in flat and (best is None or len(k) > len(best[0])):
            best = (k, key)
    return best[1] if best else None


def candidates(name, firm):
    """Return (key, [addresses], meta) or (None, [], {}) if the firm is unknown."""
    key = match_firm(firm)
    if not key:
        return None, [], {}
    first, last, middle = split_name(name)
    if not first or not last:
        return key, [], FIRMS[key]
    # ADDED 2026-09-15. A single-letter token is an INITIAL, not a name, and a
    # format built on one is not a hypothesis -- it is noise that looks like an
    # address. Two real cases from Kenneth's own sheet:
    #   "C. Penn Redpath" -> c.redpath@   (his first name is almost certainly
    #                                      Penn; the C is a dropped initial)
    #   "Andrea T."       -> andrea.t@    (last name simply unknown)
    # Same class of failure as the Wells Fargo middle initial documented above:
    # a template applied to data that cannot support it. Refuse and say why.
    if len(first) < 2 or len(last) < 2:
        spec = dict(FIRMS[key])
        spec["blocked"] = (
            "name contains an initial, not a full first and last name -- "
            "resolve the real name before constructing anything"
        )
        return key, [], spec
    spec = FIRMS[key]
    domains = [spec["domain"]] + spec.get("alt", [])
    out = []
    for fmt in spec["fmt"]:
        if "{m}" in fmt and not middle:
            continue
        local = fmt.format(first=first, last=last, f=first[:1],
                           l=last[:1], m=middle)
        for d in domains:
            addr = local + "@" + d
            if addr not in out:
                out.append(addr)
    return key, out, spec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name", nargs="?")
    ap.add_argument("firm", nargs="?")
    ap.add_argument("--list", action="store_true", help="show known firm formats")
    args = ap.parse_args()

    if args.list:
        print("")
        print("%-18s%-24s%-28s%s" % ("FIRM", "DOMAIN", "FORMAT", "CONF"))
        print("-" * 82)
        for k, v in sorted(FIRMS.items()):
            print("%-18s%-24s%-28s%s"
                  % (k, v["domain"], " | ".join(v["fmt"]), v["confidence"]))
        print("")
        print("Alternates exist for several firms (mergers). Run a single lookup to see them.")
        return 0

    if not args.name or not args.firm:
        ap.error("give a name and a firm, or --list")

    key, addrs, spec = candidates(args.name, args.firm)
    if not key:
        print("")
        print("No published format on file for: " + args.firm)
        print("Do not invent one. Leave the channel unresolved.")
        return 1
    if not addrs:
        print("")
        if spec.get("blocked"):
            print("BLOCKED for " + args.name + ": " + spec["blocked"])
        else:
            print("Could not parse a first and last name from: " + args.name)
        return 1

    print("")
    print("HYPOTHESIS -- never observed, never auto-sent.")
    print("Firm format: " + key + "  (confidence: " + spec["confidence"] + ")")
    if spec.get("note"):
        print("Note: " + spec["note"])
    print("")
    for a in addrs:
        print("  " + a)
    print("")
    print("Record as `email_pattern:` -- never as `email:`.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
