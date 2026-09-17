#!/usr/bin/env python3
"""Reachability audit for areas/network/contacts/.

Answers the only question that gates a send: for each contact, is there a
NAMED-HUMAN address we can actually write to?

Class C. No model, no keys, no network. Deterministic.

An address is only as good as who is on the other end. Four verdicts:

  named       a personal address for THIS person -> sendable
  generic     info@ / inquiries@ / ir@ -> a front desk, not the person
  mismatch    `email:` is set and its local-part names a DIFFERENT human
              -> a copy-paste error, and the verdict that blocks a send
  no-address  nothing personal on file

`mismatch` is the verdict that matters, which is why it was narrowed on
2026-09-17. It used to fire whenever a name heuristic disliked an address
found anywhere in the file, and it was reporting 25 of them with zero real
errors among them -- patterns re-read as claims, org inboxes quoted in
evidence notes, and real retrieved addresses like saccomjt@shu.edu that
simply do not look like their owner's name. A warning that cries wolf 25
times is worse than no warning, because the reader learns to skip it.

Two rules keep it honest now:

  * A claim is required. When `email:` is empty nothing has been asserted,
    so an unrelated address in the body is a quotation, not an error.
  * Provenance outranks the heuristic. A populated `email:` was retrieved
    from a first-party page under the CRM's own gate; where that evidence
    and a regex disagree, the evidence wins. The one exception is a
    local-part naming a different human, which is the actual failure mode
    this audit exists to catch.

Usage:
  python bin/network/reach_audit.py                 # all lanes, summary
  python bin/network/reach_audit.py --lane s-and-t  # one lane
  python bin/network/reach_audit.py --sendable      # named-only send list
"""
import re
import os
import glob
import argparse
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CONTACTS = os.path.join(ROOT, "areas", "network", "contacts", "*.md")

ADDR = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PLACEHOLDER = re.compile(r"example|first\.last|@firm\.com|yourname", re.I)
GENERIC_LOCAL = re.compile(
    r"^(info|inquiries|inquiry|contact|contactus|research|ir|admin|hello"
    r"|general|media|press|recruiting|careers|support|office|team|mail"
    r"|sales|help|newsletter"
    # ADDED 2026-09-17 from org routes actually recorded in this CRM.
    r"|clientservice|client|service|secretary|resident|business|alumni"
    r"|investor|staff|budget|accnj|njua|gabellicenter|memberservices"
    r"|scr|sbdc|rnsbdc|education|corporatecommunications|techunited)",
    re.I,
)

# Nicknames that legitimately shorten a first name. Extend as the CRM grows.
NICK = {
    "jonathan": ["jon"], "michael": ["mike"], "robert": ["rob", "bob"],
    "william": ["will", "bill"], "richard": ["rick"], "james": ["jim"],
    "joseph": ["joe"], "thomas": ["tom"], "christopher": ["chris"],
    "daniel": ["dan"], "matthew": ["matt"], "nicholas": ["nick"],
    "benjamin": ["ben"], "samuel": ["sam"], "edward": ["ed", "ted"],
    "kenneth": ["ken"], "gregory": ["greg"], "andrew": ["andy", "drew"],
    "steven": ["steve"], "stephen": ["steve"], "anthony": ["tony"],
    "patrick": ["pat"], "peter": ["pete"], "charles": ["charlie"],
    "alexander": ["alex"], "katherine": ["kate", "katie"],
    "tyler": ["ty"], "kimberly": ["kim"], "elizabeth": ["liz", "beth"],
    "jennifer": ["jen", "jenny"], "deborah": ["deb"], "rebecca": ["becca"],
    "timothy": ["tim"], "ronald": ["ron"], "douglas": ["doug"],
    "lawrence": ["larry"], "vincent": ["vince"], "theodore": ["ted"],
    "raymond": ["ray"], "frederick": ["fred"], "eleanor": ["ellie"],
}

# ADDED 2026-09-17: esq/esquire/jd/md/dds/cme/caia/frm/cfp.
# `esq` was the live bug -- "Ferlanda Fox Nixon, Esq." parsed its surname as
# "esq", so `fnixon@newarkrbp.org` (a first-party retrieved address) was called
# a mismatch. A credential read as a surname breaks every name test downstream.
SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "cfa", "cpa", "phd", "mba", "cfp",
            "esq", "esquire", "jd", "md", "dds", "caia", "frm", "cme"}

# Consumer mail domains. A firm address here is a category error, and a
# free-mail local-part that does not match the contact's own name is usually a
# shared/club mailbox mis-filed against a person.
FREEMAIL = {"gmail.com", "googlemail.com", "yahoo.com", "ymail.com",
            "outlook.com", "hotmail.com", "live.com", "msn.com",
            "icloud.com", "me.com", "mac.com", "aol.com",
            "protonmail.com", "proton.me", "gmx.com", "zoho.com"}


def frontmatter(text, key):
    """Read a key from the YAML frontmatter block ONLY.

    SCOPED 2026-09-17. This used to scan the whole file, so any body line
    beginning `key:` at column 0 was read as a frontmatter value. That is not
    hypothetical -- `xiaoqing-eleanor-xu.md` opens a prose line with "email:"
    and it was already inflating the `reachable_email` rollup in state.md by
    one. A `^key:` scanner over a Markdown body is a parser bug waiting for
    whichever contact writes the wrong word at the start of a line.
    """
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    block = m.group(1) if m else text
    m = re.search(r"^" + re.escape(key) + r":[ \t]*(.*)$", block, re.M)
    return m.group(1).strip().strip('"') if m else ""


def name_parts(name):
    """Word tokens of a person's name, minus initials and generational suffixes."""
    return [w.lower() for w in re.findall(r"[A-Za-z]{2,}", name)
            if w.lower() not in SUFFIXES]


def local_matches_name(local, name):
    """True if the address local-part plausibly belongs to this person."""
    flat = re.sub(r"[^a-z]", "", local.lower())
    parts = name_parts(name)
    if not parts or not flat:
        return False
    first, last = parts[0], parts[-1]

    # Surname inside the local-part is the strongest signal.
    if len(last) >= 4 and last in flat:
        return True
    # First name, or a recognised nickname of it, at the start.
    for cand in [first] + NICK.get(first, []):
        if len(cand) >= 3 and flat.startswith(cand):
            return True
    # first-initial + surname, e.g. jsaluzzi for Joseph Saluzzi
    if (first[0] + last) in flat:
        return True
    # first name + surname initial, e.g. kimu for Kim Unger. Guard on length so
    # a two-letter first name cannot match half the alphabet.
    #
    # The nickname list has to be consulted HERE too, not just in the
    # starts-with test above. Kimberly Unger's real, retrieved address is
    # `kimu@stany.org`: "kim" + "u". Checking only the full first name looks for
    # "kimberlyu" and misses it -- which held her draft out of the outbox.
    for cand in [first] + NICK.get(first, []):
        if len(cand) >= 3 and flat == cand + last[0]:
            return True
    # ADDED 2026-09-17. Institutional accounts truncate. Two retrieved, verified
    # addresses in this CRM are built this way and were both being called
    # mismatches: ifloresc@stevens.edu (Ionut Florescu -- first initial plus a
    # CUT surname) and saccomjt@shu.edu (John Saccoman -- a surname prefix plus
    # initials). Require a 4+ character surname prefix so the test stays tight.
    if len(last) >= 5:
        for cut in range(len(last), 3, -1):
            stem = last[:cut]
            if flat.startswith(first[0] + stem) or flat.startswith(stem):
                return True
    # University-style initials + digits, e.g. pxk583 for Petter X. Kolm
    if re.match(r"^[a-z]{2,3}[0-9]{2,}$", local.lower()):
        if flat[0] == first[0] and (len(parts) < 2 or last[0] in flat[:3]):
            return True
    return False


def domain_core(domain):
    """Last meaningful label of a domain: 'roberts-ryan.com' -> 'robertsryan'."""
    core = re.sub(r"\.(com|org|net|edu|gov|io|co|us|uk)$", "", domain.lower())
    core = core.split(".")[-1]
    return re.sub(r"[^a-z]", "", core)


def classify(addr, name, firm, retrieved=False):
    """Verdict for one address.

    `retrieved=True` means this address came out of the contact's `email:`
    field -- i.e. it was pulled from a first-party page under the CRM's own
    gate. Pass it whenever you know that, because provenance outranks the name
    heuristic and this is where that rule has to live.

    MOVED HERE 2026-09-17, and the move was forced by a real miss. The rule was
    originally written inside load(), so it only protected reach_audit's own
    report. render_email_drafts.py calls classify() directly -- and it HELD
    Kimberly Unger's draft because `kimu@stany.org` does not look like
    "Kimberly Unger", even though that address was retrieved verbatim off her
    own organisation's SEC comment-letter letterhead. A guard that lives in one
    caller is not a guard; the send path was the caller that mattered.
    """
    local, _, domain = addr.partition("@")
    if GENERIC_LOCAL.match(local):
        return "generic", "front desk, not the person"
    if local_matches_name(local, name):
        return "named", ""
    # Local-part shaped like a person's name -- but not THIS person's. This is
    # the one failure retrieval CANNOT excuse: a correctly-retrieved address can
    # still have been filed against the wrong contact, which is exactly the
    # jonathan-berg.md case (jon@crossingbridge.com is Jonathan BARKOE's).
    if re.match(r"^[a-z]+[._][a-z]+$", local.lower()):
        return "mismatch", "local-part names a different human"
    # A free-mail address whose local-part does NOT match the person is the
    # shape of a shared or club mailbox filed against an individual --
    # `rulibor@gmail.com` sitting on Katherine Lombardi (it is the Rutgers
    # LIBOR club's). Provenance must NOT wave this through: "retrieved" only
    # says somebody published it, not that it is hers.
    if domain.lower() in FREEMAIL:
        return "mismatch", "free-mail address whose local-part is not this person"
    if retrieved:
        # Provenance clears only the WEAK verdicts below -- a local-part that
        # merely fails a name regex, and a domain that does not textually
        # resemble the firm. Both are heuristics that institutions routinely
        # violate: saccomjt@shu.edu is John Saccoman's real netID mailbox, and
        # "shu" appears nowhere in "Seton Hall University".
        return "named", ""
    core = domain_core(domain)
    firm_flat = re.sub(r"[^a-z]", "", firm.lower())
    if core and firm_flat and core not in firm_flat:
        return "mismatch", "domain '" + domain + "' unrelated to stated firm"
    return "mismatch", "local-part does not match the name"


def load():
    rows = []
    for path in sorted(glob.glob(CONTACTS)):
        if os.path.basename(path).lower() == "readme.md":
            continue
        text = open(path, encoding="utf-8", errors="replace").read()
        name = frontmatter(text, "name")
        if not name:
            continue
        firm = frontmatter(text, "firm")

        # The `email:` field is the answer when it is set -- it means a personal
        # address was retrieved from a first-party page. Fall back to scanning the
        # file only when it is empty.
        #
        # FIXED 2026-09-17. This used to take addrs[0] -- the FIRST address anywhere
        # in the file -- which is usually an address quoted in an evidence or notes
        # section about somebody else. That produced 27 "mismatch" verdicts that were
        # audit artifacts rather than data errors, and it buried the real ones. When
        # the field is empty, prefer a NAMED address from the body over the first one
        # found, so a stray org inbox in the notes cannot outrank the person's own
        # address further down.
        addr = frontmatter(text, "email")
        retrieved = bool(addr)
        if not addr:
            # BODY ONLY, and never the file's own `email_pattern`. Scanning the
            # frontmatter re-reads a HYPOTHESIS as though it were an address on
            # file -- it was reporting yukai@octalysisgroup.com and
            # tokat-acikel.yesim@principal.com as mismatches when both are
            # correctly-parked patterns, not claimed addresses.
            m = re.match(r"^---\r?\n.*?\r?\n---\r?\n", text, re.S)
            body = text[m.end():] if m else text
            banned = {frontmatter(text, "email_pattern").lower()} - {""}
            seen = []
            for a in ADDR.findall(body):
                if (not PLACEHOLDER.search(a) and a not in seen
                        and a.lower() not in banned):
                    seen.append(a)
            named = [a for a in seen if classify(a, name, firm)[0] == "named"]
            # `inbox:` is the recorded org route. It is not a personal address,
            # so it never outranks a named one -- but when nothing else exists
            # it is what the file actually holds, and reporting it as
            # "no address" would hide a real (if weak) way to reach the org.
            addr = named[0] if named else (seen[0] if seen
                                           else frontmatter(text, "inbox"))

        rec = {
            "file": os.path.basename(path),
            "name": name,
            "firm": firm,
            "role": frontmatter(text, "role"),
            "lane": frontmatter(text, "network"),
            "priority": frontmatter(text, "priority"),
            "first_touch": frontmatter(text, "first_touch"),
            "addr": addr,
        }
        if rec["addr"]:
            # `retrieved` is passed through so the provenance rule applies once,
            # inside classify(), for every caller -- not re-implemented here.
            rec["verdict"], rec["why"] = classify(rec["addr"], name, firm,
                                                  retrieved=retrieved)
            # PROVENANCE OUTRANKS THE HEURISTIC, added 2026-09-17.
            #
            # A populated `email:` means the address was RETRIEVED from a
            # first-party page under the CRM's own gate. The name test is a
            # guess about that evidence, and where the two disagree the
            # evidence wins. Institutions do not name mailboxes to satisfy a
            # regex: saccomjt@shu.edu, ifloresc@stevens.edu, kimu@stany.org and
            # ty@healthymarkets.org are all real, all retrieved, and all looked
            # like mismatches here.
            #
            # Two verdicts still survive, because both describe a hazard the
            # provenance does NOT clear: `generic` (the address reaches a front
            # desk, whoever put it there) and a local-part that names a
            # DIFFERENT human, which is the copy-paste error this audit exists
            # to catch.
            # (The provenance rule itself now lives in classify(), which is
            # passed `retrieved` above. Do not re-implement it here -- keeping a
            # second copy in this function is what hid the Unger bug from the
            # send path for a whole pass.)

            # MISMATCH REQUIRES A CLAIM, added 2026-09-17.
            #
            # `mismatch` means "the address on file for this person is not
            # theirs" -- a data error worth blocking a send over. When `email:`
            # is EMPTY nothing has been claimed, so an unrelated address found
            # in the body is just a quotation in an evidence note. Reporting 19
            # of those under "fix before any send" trains the reader to skip the
            # warning, which costs exactly when a real one appears.
            if not retrieved and rec["verdict"] == "mismatch":
                rec["verdict"] = "no-address"
                rec["why"] = "no address on file (body mentions " \
                             + rec["addr"] + ", not theirs)"
                rec["addr"] = ""
        else:
            rec["verdict"], rec["why"] = "no-address", "nothing to send to"
        rows.append(rec)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", help="restrict to one network lane")
    ap.add_argument("--sendable", action="store_true",
                    help="named-human addresses only -- the actual send list")
    args = ap.parse_args()

    rows = load()
    if args.lane:
        rows = [r for r in rows if r["lane"] == args.lane]
    if args.sendable:
        rows = [r for r in rows if r["verdict"] == "named"]

    scope = args.lane or "all lanes"
    print("")
    print("Reachability audit -- " + scope + " -- " + str(len(rows)) + " contact(s)")
    print("")

    if args.sendable:
        order = {"high": 0, "medium": 1, "low": 2, "": 3}
        rows.sort(key=lambda r: (order.get(r["priority"], 3), r["name"]))
        print("%-24s%-40s%-8s%s" % ("NAME", "FIRM", "PRI", "ADDRESS"))
        print("-" * 128)
        for r in rows:
            print("%-24s%-40s%-8s%s"
                  % (r["name"][:23], r["firm"][:38], r["priority"], r["addr"]))
        return

    by_lane = {}
    for r in rows:
        by_lane.setdefault(r["lane"] or "(none)", Counter())[r["verdict"]] += 1

    print("%-12s%7s%9s%10s%9s%7s"
          % ("LANE", "NAMED", "GENERIC", "MISMATCH", "NO ADDR", "TOTAL"))
    print("-" * 54)
    for lane, c in sorted(by_lane.items(), key=lambda kv: -sum(kv[1].values())):
        print("%-12s%7d%9d%10d%9d%7d"
              % (lane, c["named"], c["generic"], c["mismatch"],
                 c["no-address"], sum(c.values())))
    tot = Counter(r["verdict"] for r in rows)
    print("-" * 54)
    print("%-12s%7d%9d%10d%9d%7d"
          % ("TOTAL", tot["named"], tot["generic"], tot["mismatch"],
             tot["no-address"], len(rows)))

    fresh = sum(1 for r in rows
                if r["verdict"] == "named" and not r["first_touch"])
    ever = sum(1 for r in rows if r["first_touch"])
    print("")
    print("Sendable now (named address, never touched): " + str(fresh))
    print("Ever sent: " + str(ever))

    bad = [r for r in rows if r["verdict"] == "mismatch"]
    if bad:
        print("")
        print("!! " + str(len(bad)) + " MISMATCH -- fix before any send:")
        print("")
        for r in sorted(bad, key=lambda r: r["name"]):
            print("  %-24s%-40s%s" % (r["name"][:23], r["addr"], r["why"]))
            print("  %-24s%s" % ("", r["file"]))


if __name__ == "__main__":
    main()
