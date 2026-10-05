#!/usr/bin/env python3
"""Per-domain email-format confidence, built ONLY from observed outcomes.

Class C. No model, no network, no keys. Deterministic. Writes two files:

    areas/network/learning/pattern-confidence.json   (machine)
    areas/network/learning/pattern-confidence.md     (Kenneth)

WHY. `email_patterns.py` holds a hand-written `confidence` per firm. That
number is a claim about the world written once and never checked against it.
This ledger replaces the claim with evidence, per DOMAIN:

  observed   a first-party address on file (`email:`) whose local part we can
             explain from the person's name -> one vote for that schema.
             An address we cannot explain from the name (a netID, a middle
             initial, a nickname) is counted as `unexplained`, which is itself
             evidence that patterns at this domain break.
  evidence   addresses for OTHER people at the firm, published first-party,
             recorded by extro in learning/firm-format-evidence.md.
  bounced    a pattern address that came back 550 / user unknown
             (`email_bounced:` stamped by mail_sync.py). Kills that guess.
  replied    a reply to a pattern address (outcomes.jsonl replied_at with
             address_tier=pattern) -> that guess was right.

VERDICTS (per domain), strictest first:

  dead       a pattern at this domain bounced user-unknown and nothing has
             replied since. Do not send any constructed address there.
  mixed      two or more schemas observed on the one domain, or more than a
             quarter of observed addresses unexplained. No format to infer.
  confirmed  >= 3 observed addresses, one schema, nothing unexplained beyond
             the quarter, no bounce. A constructed address for a SIMPLE name
             is reasonable -- still a hypothesis, still labelled `pattern`.
  thin       fewer than 3 observations. Treat as unknown.

A 10-05 "message blocked / rejected" error is Google refusing to send, NOT
evidence about the address. Only user-unknown bounces count here.

    python bin/network/pattern_ledger.py              # rebuild + summary
    python bin/network/pattern_ledger.py --hold       # pattern contacts to hold
    python bin/network/pattern_ledger.py --check ADDR # verdict for one address
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
CONTACTS = REPO / "areas" / "network" / "contacts"
LEARNING = REPO / "areas" / "network" / "learning"
OUTCOMES = LEARNING / "outcomes.jsonl"
EVIDENCE = LEARNING / "firm-format-evidence.md"
OUT_JSON = LEARNING / "pattern-confidence.json"
OUT_MD = LEARNING / "pattern-confidence.md"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "cfa", "cpa", "phd", "mba", "cfp"}
# Webmail and university domains say nothing about a firm's format.
NOT_A_FIRM = {"gmail.com", "yahoo.com", "outlook.com", "hotmail.com", "icloud.com",
              "aol.com", "me.com", "protonmail.com", "live.com", "msn.com"}
USER_UNKNOWN = re.compile(r"550|user unknown|address not found|does not exist|"
                          r"no such user|mailbox unavailable|recipient (?:address )?rejected|"
                          r"5\.1\.1", re.I)

# First names that are usually a short form of another (Nasdaq prints nick.
# beside nicholas.; extro 2026-10-05: Jeff vs Jeffrey, Will vs William).
SHORT_FORMS = {"jeff", "will", "bill", "bob", "rob", "robby", "mike", "chris", "dave", "tom",
               "jim", "joe", "dan", "danny", "matt", "nick", "alex", "sam", "ben", "tony",
               "steve", "kate", "katie", "liz", "beth", "jen", "jenny", "andy", "greg", "ed",
               "ted", "ken", "rick", "rich", "ron", "don", "pat", "tim", "jon", "josh", "zach",
               "fred", "frank", "gabe", "jake", "max", "nate", "pete", "phil", "ray", "russ",
               "stan", "vince", "abby", "becky", "cathy", "chrissy", "debbie", "maggie",
               "meg", "sue", "vicky", "ally", "nikki", "tommy", "johnny", "jack"}

MIN_CONFIRM = 3
UNEXPLAINED_MAX = 0.25


# ------------------------------------------------------------------ parsing

def front(path: Path) -> dict:
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    if not text.startswith("---"):
        return {}
    head = text.split("\n---", 1)[0]
    out = {}
    for line in head.splitlines()[1:]:
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            v = re.sub(r"\s+#.*$", "", m.group(2)).strip().strip('"').strip("'")
            out[m.group(1)] = v
    return out


def clean_name(name: str) -> str:
    """Drop role text: 'Lee McEntire (Investors)' -> 'Lee McEntire'."""
    return re.sub(r"\s*[\(\[][^)\]]*[\)\]]", "", name or "").split(",")[0].strip()


def name_parts(name: str) -> tuple[str, str, str]:
    name = clean_name(name)
    toks = [re.sub(r"[^a-z]", "", w.lower()) for w in re.findall(r"[A-Za-z'-]+", name or "")]
    toks = [t for t in toks if t and t not in SUFFIXES]
    if len(toks) < 2:
        return "", "", ""
    return toks[0], toks[-1], (toks[1][:1] if len(toks) > 2 else "")


def schemas_for(first: str, last: str, mid: str) -> dict[str, str]:
    """schema label -> the local part that schema predicts for this name."""
    if not first or not last:
        return {}
    f, l = first[0], last[0]
    s = {
        "first.last": f"{first}.{last}", "firstlast": f"{first}{last}",
        "first_last": f"{first}_{last}", "first-last": f"{first}-{last}",
        "flast": f"{f}{last}", "f.last": f"{f}.{last}", "firstl": f"{first}{l}",
        "first": first, "last": last, "lastf": f"{last}{f}", "last.first": f"{last}.{first}",
    }
    if mid:
        s["first.m.last"] = f"{first}.{mid}.{last}"
        s["fmlast"] = f"{f}{mid}{last}"
    return s


def explain(local: str, name: str) -> str:
    """The schema that produces `local` from `name`, or '' if none does."""
    local = re.sub(r"[^a-z._-]", "", local.lower())
    for label, pred in schemas_for(*name_parts(name)).items():
        if pred == local:
            return label
    return ""


def is_simple(name: str) -> bool:
    """Names that patterns get right. Mirrors email_patterns.py's refusal list."""
    # A bracketed second name ('Vina (Tailor) Reddy') is a maiden/preferred
    # name: which one the mailbox uses is unknowable. Middle names are fine --
    # a first.last schema ignores them, and a first.m.last schema would show up
    # in the domain's observed schemas and mark it mixed.
    if re.search(r"[\(\[\"]", name or ""):
        return False
    raw = re.findall(r"[A-Za-z'-]+", name or "")
    raw = [w for w in raw if w.lower().strip(".") not in SUFFIXES and len(w.strip(".")) > 1]
    if len(raw) < 2:
        return False
    first, last = raw[0], raw[-1]
    if first.lower() in SHORT_FORMS:
        return False                      # Jeff vs Jeffrey: the mailbox could be either
    return "-" not in last and "'" not in last and len(last) >= 5


def evidence_rows() -> list[tuple[str, str, str]]:
    """(name, address, source) from extro's firm-format-evidence.md.

    Accepts table rows `| Name | addr | url |` and list lines
    `- Name -- addr -- url`. Anything without an address is skipped."""
    if not EVIDENCE.exists():
        return []
    out = []
    for line in EVIDENCE.read_text(encoding="utf-8", errors="replace").splitlines():
        m = EMAIL.search(line)
        if not m:
            continue
        cells = [c.strip(" *`") for c in re.split(r"\s+--\s+|\|", line.strip(" -|")) if c.strip(" *`")]
        name = next((c for c in cells if not EMAIL.search(c) and not c.startswith("http")
                     and re.search(r"[A-Za-z]{2,}\s+[A-Za-z]", c)), "")
        src = next((c for c in cells if c.startswith("http")), "")
        if name:
            out.append((name, m.group(0).lower(), src))
    return out


def outcomes() -> dict[str, dict]:
    rows = {}
    if OUTCOMES.exists():
        for line in OUTCOMES.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
                rows[r["id"]] = r
            except (json.JSONDecodeError, KeyError):
                continue
    return rows


# ------------------------------------------------------------------ build

def domain_of(addr: str) -> str:
    return addr.rsplit("@", 1)[-1].lower() if "@" in addr else ""


def build() -> dict:
    led: dict[str, dict] = {}

    def d(dom: str) -> dict:
        return led.setdefault(dom, {"schemas": {}, "unexplained": [], "observed": 0,
                                    "pattern_contacts": [], "bounced": [], "replied": []})

    outs = outcomes()
    seen_obs: set[str] = set()

    def observe(name: str, addr: str, why: str) -> None:
        dom = domain_of(addr)
        if not dom or dom in NOT_A_FIRM or dom.endswith(".edu") or addr in seen_obs:
            return
        seen_obs.add(addr)
        row = d(dom)
        row["observed"] += 1
        sch = explain(addr.split("@")[0], name)
        if sch:
            row["schemas"][sch] = row["schemas"].get(sch, 0) + 1
        else:
            row["unexplained"].append(f"{addr} ({name}; {why})")

    for p in sorted(CONTACTS.glob("*.md")):
        fm = front(p)
        name, cid = fm.get("name", ""), p.stem
        email = (fm.get("email") or "").lower()
        if EMAIL.fullmatch(email or "x"):
            observe(name, email, "contact file")
        pat = (fm.get("email_pattern") or "").lower()
        if not EMAIL.fullmatch(pat or "x"):
            continue
        row = d(domain_of(pat))
        rec = {"id": cid, "name": name, "address": pat, "simple_name": is_simple(name),
               "network": fm.get("network", ""), "priority": fm.get("priority", ""),
               "has_verified_email": bool(email)}
        row["pattern_contacts"].append(rec)
        dead = fm.get("email_bounced", "")
        if dead and pat in dead.lower() and USER_UNKNOWN.search(dead):
            row["bounced"].append({"id": cid, "address": pat, "note": dead})
        o = outs.get(cid)
        if o and o.get("replied_at") and o.get("address_tier") == "pattern":
            row["replied"].append({"id": cid, "address": pat, "replied_at": o["replied_at"]})
            observe(name, pat, "pattern address replied")

    for name, addr, src in evidence_rows():
        observe(name, addr, src or "firm-format-evidence.md")

    for dom, row in led.items():
        row["verdict"], row["why"] = verdict(row)
    return {"generated": dt.datetime.now().isoformat(timespec="seconds"),
            "rules": {"min_confirm": MIN_CONFIRM, "unexplained_max": UNEXPLAINED_MAX},
            "domains": dict(sorted(led.items()))}


def verdict(row: dict) -> tuple[str, str]:
    obs, sch, unx = row["observed"], row["schemas"], len(row["unexplained"])
    # One bounce kills that ONE guess (hold_list handles it). A domain is dead
    # only on >= 2 user-unknown bounces with no reply: a single bounce may be a
    # misspelled name (micheal.brown@, 2026-10-05), not a wrong format.
    if len(row["bounced"]) >= 2 and not row["replied"]:
        return "dead", f"{len(row['bounced'])} pattern addresses bounced user-unknown"
    if len(sch) >= 2:
        return "mixed", "schemas " + ", ".join(f"{k}x{v}" for k, v in sch.items())
    if obs and unx / obs > UNEXPLAINED_MAX and obs >= 2:
        return "mixed", f"{unx}/{obs} observed addresses not derivable from the name"
    if obs >= MIN_CONFIRM and len(sch) == 1:
        return "confirmed", f"{obs} observed, all {next(iter(sch))}"
    return "thin", f"{obs} observation(s)"


def hold_list(led: dict) -> list[dict]:
    """Pattern contacts that should NOT get the constructed address."""
    out = []
    for dom, row in led["domains"].items():
        for c in row["pattern_contacts"]:
            if c["has_verified_email"]:
                continue
            why = ""
            if any(b["id"] == c["id"] for b in row["bounced"]):
                why = "this address bounced"
            elif row["verdict"] in ("dead", "mixed"):
                why = f"domain {row['verdict']}: {row['why']}"
            elif row["verdict"] == "thin":
                why = f"domain thin ({row['why']})"
            elif not c["simple_name"]:
                why = "confirmed format, but the name is not simple"
            if why:
                out.append({**c, "domain": dom, "why": why})
    return out


def check(addr: str, led: dict) -> str:
    row = led["domains"].get(domain_of(addr.lower()))
    if not row:
        return f"{addr}: no evidence for {domain_of(addr)} -- thin, treat as unknown"
    return f"{addr}: {row['verdict']} -- {row['why']}"


# ------------------------------------------------------------------ output

def write(led: dict) -> None:
    LEARNING.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    doms = led["domains"]
    count = {v: sum(1 for r in doms.values() if r["verdict"] == v)
             for v in ("confirmed", "thin", "mixed", "dead")}
    pats = [c for r in doms.values() for c in r["pattern_contacts"] if not c["has_verified_email"]]
    holds = hold_list(led)
    lines = [
        "# Email pattern confidence",
        "",
        f"Generated {led['generated']} by `bin/network/pattern_ledger.py` (Class C, no network).",
        "Built from observed outcomes only: first-party addresses on file, extro's",
        "`firm-format-evidence.md`, user-unknown bounces and replies. A Google",
        "'message blocked' error is not evidence about an address and is ignored.",
        "",
        f"**Domains:** {count['confirmed']} confirmed, {count['thin']} thin, "
        f"{count['mixed']} mixed, {count['dead']} dead.",
        f"**Guessed addresses with no verified email:** {len(pats)}. "
        f"**Hold:** {len(holds)}. **Usable as a labelled guess:** {len(pats) - len(holds)}.",
        "",
        "## Domains with a verdict other than thin",
        "",
        "| domain | verdict | why | guessed contacts |",
        "|---|---|---|---|",
    ]
    for dom, r in doms.items():
        if r["verdict"] != "thin":
            lines.append(f"| {dom} | **{r['verdict']}** | {r['why']} | {len(r['pattern_contacts'])} |")
    lines += ["", "## Bounced (user unknown)", ""]
    bounced = [b for r in doms.values() for b in r["bounced"]]
    lines += [f"- `{b['id']}` {b['address']}: {b['note']}" for b in bounced] or ["- none on file"]
    lines += ["", "## Unexplained observed addresses (where patterns break)", ""]
    unx = [(dom, u) for dom, r in doms.items() for u in r["unexplained"]]
    lines += [f"- {dom}: {u}" for dom, u in unx] or ["- none"]
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hold", action="store_true", help="list pattern contacts to hold")
    ap.add_argument("--check", metavar="ADDR")
    ap.add_argument("--no-write", action="store_true")
    a = ap.parse_args()
    led = build()
    if not a.no_write:
        write(led)
    if a.check:
        print(check(a.check, led))
        return 0
    doms = led["domains"]
    for v in ("confirmed", "mixed", "dead"):
        names = [k for k, r in doms.items() if r["verdict"] == v]
        print(f"{v:9} {len(names):3}  {', '.join(names[:12])}")
    print(f"thin      {sum(1 for r in doms.values() if r['verdict'] == 'thin'):3}")
    holds = hold_list(led)
    pats = [c for r in doms.values() for c in r["pattern_contacts"] if not c["has_verified_email"]]
    print(f"\nguessed, no verified email: {len(pats)}   hold: {len(holds)}   "
          f"usable as labelled guess: {len(pats) - len(holds)}")
    if a.hold:
        for h in sorted(holds, key=lambda h: (h["network"] != "s-and-t", h["priority"] != "high", h["id"])):
            print(f"  HOLD {h['id']:28} {h['address']:40} {h['why']}")
    if not a.no_write:
        print(f"\nwrote {OUT_JSON.relative_to(REPO)} and {OUT_MD.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
