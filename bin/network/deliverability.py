#!/usr/bin/env python3
"""Deliverability check for every address recorded in areas/network/contacts/.

Class C. No model, no keys, no account. One DNS lookup per DOMAIN (not per
contact), cached to disk.

THE QUESTION THIS ANSWERS, and it is not the one reach_audit.py answers.
`reach_audit` asks "is there a named human on the other end of this address" --
a question about WHO. This asks "can mail physically reach that domain at all"
-- a question about WHETHER. An address can pass the first test completely and
still be impossible to send to.

WHY IT EXISTS. On 2026-09-17 a retrieval agent recovered sean@dadashi.com from
Sean Dadashi's own GitHub commit metadata. Correct address, correct person,
first-party source, would have passed every check this CRM had. dadashi.com
publishes NO MX RECORD, so the domain accepts no mail and the address is
undeliverable. It was caught by one manual nslookup. A check that only runs
when somebody remembers to run it is not a check.

WHAT A RESULT MEANS:
  ok        the domain publishes MX. Mail can reach it. This says NOTHING
            about whether the specific mailbox exists -- only a send finds out.
  NO-MX     the domain resolves but publishes no mail exchanger. Undeliverable.
            Do not put such an address in `email:`; that field's contract is
            "Kenneth can send to it today".
  NXDOMAIN  the domain does not resolve at all. Usually a typo or a dead firm.
  unknown   the lookup failed (no network, DNS timeout). NOT a negative result.
            Never demote an address on `unknown` -- absence of an answer is not
            an answer, which is the same discipline the retrieval tier uses.

Usage:
  python bin/network/deliverability.py            # report, all lanes
  python bin/network/deliverability.py --bad      # only the problems
  python bin/network/deliverability.py --refresh  # ignore the cache
"""
import re
import os
import sys
import json
import glob
import argparse
import subprocess

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTACTS = os.path.join(ROOT, "areas", "network", "contacts", "*.md")
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".mx-cache.json")


def frontmatter(text, key):
    """Frontmatter block only -- a body line starting `email:` is not a field."""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    block = m.group(1) if m else text
    m = re.search(r"^" + re.escape(key) + r":[ \t]*(.*)$", block, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


# PUBLIC RESOLVERS, AND NEVER THE LOCAL ONE. This is not a preference.
#
# Kenneth's box sits on the Seton Hall network, whose internal DNS serves a
# split-horizon view: `nslookup -type=MX shu.edu` against the default resolver
# returns an SOA record and NO mail exchanger -- byte-for-byte the same shape
# as a domain that genuinely publishes no MX. The first draft of this script
# used the default resolver and confidently reported shu.edu as undeliverable,
# which would have condemned all 17 verified Seton Hall faculty addresses, the
# best-evidenced block in the whole CRM.
#
# A checker that destroys good data is worse than no checker. Query a resolver
# outside the network, and require two of them to agree before believing a
# NEGATIVE.
RESOLVERS = ["8.8.8.8", "1.1.1.1"]


def _probe(domain, server):
    """One nslookup against one resolver -> 'ok' | 'NO-MX' | 'NXDOMAIN' | 'unknown'."""
    try:
        p = subprocess.run(["nslookup", "-type=MX", domain, server],
                           capture_output=True, text=True, timeout=15)
    except Exception:
        return "unknown"
    low = ((p.stdout or "") + (p.stderr or "")).lower()
    if "mail exchanger" in low:
        return "ok"
    if "non-existent domain" in low or "nxdomain" in low:
        return "NXDOMAIN"
    if "timed out" in low or "no response from server" in low or "unspecified error" in low:
        return "unknown"
    # Answered, but carried no MX -- an SOA-only reply.
    if "primary name server" in low or "authoritative answer" in low or "name:" in low:
        return "NO-MX"
    return "unknown"


def lookup_mx(domain):
    """Return 'ok' | 'NO-MX' | 'NXDOMAIN' | 'unknown', resolved conservatively.

    Shells out to nslookup because dnspython is not installed and this layer is
    not worth a dependency.

    Asymmetric burden of proof, deliberately. A single `ok` is believed -- an MX
    record that exists cannot be a false positive. A NEGATIVE needs both
    resolvers to agree, because a negative is what demotes a retrieved address,
    and one bad resolver answer must never be able to do that on its own. Any
    disagreement, timeout or unparsed reply returns `unknown`, which changes
    nothing.
    """
    seen = []
    for server in RESOLVERS:
        v = _probe(domain, server)
        if v == "ok":
            return "ok"
        seen.append(v)
    if seen and all(s == seen[0] for s in seen) and seen[0] in ("NO-MX", "NXDOMAIN"):
        return seen[0]
    return "unknown"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bad", action="store_true", help="only show problems")
    ap.add_argument("--refresh", action="store_true", help="ignore the cache")
    args = ap.parse_args()

    cache = {}
    if os.path.exists(CACHE) and not args.refresh:
        try:
            cache = json.load(open(CACHE, encoding="utf-8"))
        except Exception:
            cache = {}

    # field -> [(contact, address)]
    rows = []
    for path in sorted(glob.glob(CONTACTS)):
        if os.path.basename(path).lower() == "readme.md":
            continue
        text = open(path, encoding="utf-8", errors="replace").read()
        name = frontmatter(text, "name")
        if not name:
            continue
        for field in ("email", "inbox", "email_pattern"):
            addr = frontmatter(text, field)
            if addr and "@" in addr:
                rows.append((field, name, addr, os.path.basename(path)))

    domains = sorted({a.rsplit("@", 1)[1].lower() for _f, _n, a, _p in rows})
    fresh = 0
    for d in domains:
        if d not in cache:
            cache[d] = lookup_mx(d)
            fresh += 1
    try:
        json.dump(cache, open(CACHE, "w", encoding="utf-8"), indent=1, sort_keys=True)
    except Exception:
        pass

    order = {"email": 0, "inbox": 1, "email_pattern": 2}
    rows.sort(key=lambda r: (order.get(r[0], 9), r[1]))

    counts = {}
    problems = []
    for field, name, addr, f in rows:
        v = cache.get(addr.rsplit("@", 1)[1].lower(), "unknown")
        counts[(field, v)] = counts.get((field, v), 0) + 1
        if v in ("NO-MX", "NXDOMAIN"):
            problems.append((field, name, addr, v, f))

    print("")
    print("Deliverability -- %d addresses across %d domains (%d looked up fresh)"
          % (len(rows), len(domains), fresh))
    print("")
    print("%-16s%8s%8s%11s%10s" % ("FIELD", "ok", "NO-MX", "NXDOMAIN", "unknown"))
    print("-" * 53)
    for field in ("email", "inbox", "email_pattern"):
        if not any(k[0] == field for k in counts):
            continue
        print("%-16s%8d%8d%11d%10d" % (
            field,
            counts.get((field, "ok"), 0),
            counts.get((field, "NO-MX"), 0),
            counts.get((field, "NXDOMAIN"), 0),
            counts.get((field, "unknown"), 0)))
    print("")

    if not problems:
        print("No undeliverable domain found.")
        print("`ok` means the DOMAIN accepts mail. Whether the MAILBOX exists,")
        print("only a send finds out -- this check cannot tell you that.")
        return 0

    print("!! %d UNDELIVERABLE -- the domain cannot receive mail:" % len(problems))
    print("")
    for field, name, addr, v, f in problems:
        flag = "  <-- in `email:`, which promises it is sendable TODAY" \
               if field == "email" else ""
        print("  %-9s %-24s %-34s %s%s" % (v, name[:23], addr, field, flag))
        print("            %s" % f)
    print("")
    print("An address here can be perfectly correct and still impossible to send to.")
    print("Move it out of `email:` and record why, the way sean-dadashi.md does.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
