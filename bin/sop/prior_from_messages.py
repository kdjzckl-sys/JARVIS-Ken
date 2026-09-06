#!/usr/bin/env python3
"""Derive the already-contacted sheet from LinkedIn's own messages.csv.

Class C. Stdlib only, no model, no keys, no network.

WHY THIS FILE EXISTS
--------------------
`docs/primerica-sop.md` section 3.2 spends a page on how to get the prior-contact
sheet out of `kenneth.lionel73@`, because the Drive connector here runs as a
different account. Both routes it lists are chores.

The LinkedIn export already contains the answer. `messages.csv` is every
conversation Kenneth has had on the platform -- which, for a lane whose outreach
happens on LinkedIn, is a better record of "who have I already talked to" than a
hand-maintained sheet ever was. It is also already on disk, so the identity wall
in section 3.2 does not apply to it at all.

This converts that file into the two-column CSV `import_warm_list.py` expects at
`--already-contacted`. It writes names and profile slugs and NOTHING ELSE -- no
message bodies, no dates, no subjects. Message content is other people's words
about their own lives and it has no business in an outreach list.

WHAT IT DOES NOT DO
-------------------
It does not decide anyone is contactable. It produces an EXCLUSION list; every
name it emits is a person the importer will route to `prior_contact`, which does
not send. Over-including here is safe. Under-including is the failure -- sending
touch one to someone mid-conversation is the fastest way to look automated to
someone who knows you.

USAGE
  python bin/sop/prior_from_messages.py <export>/messages.csv --me "Kenneth Lionel"
  python bin/sop/prior_from_messages.py <export>/messages.csv --me "Kenneth Lionel" --out areas/primerica/prior-contact.csv
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
ENC = "utf-8-sig"
DEFAULT_OUT = REPO / "areas" / "primerica" / "prior-contact.csv"

# messages.csv rows can carry a whole conversation in one cell.
csv.field_size_limit(10 ** 7)


def name_key(s: str) -> str:
    return re.sub(r"[^a-z]", "", (s or "").lower())


def slug_of(url: str) -> str:
    m = re.search(r"linkedin\.com/in/([^/?\s]+)", url or "", re.I)
    return m.group(1).strip("/") if m else ""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="Turn LinkedIn messages.csv into an already-contacted sheet. Never sends.")
    ap.add_argument("messages", help="path to messages.csv from the LinkedIn export")
    ap.add_argument("--me", required=True,
                    help="Kenneth's own display name exactly as LinkedIn writes it, "
                         "so his own sent messages do not become a contact")
    ap.add_argument("--out", default=str(DEFAULT_OUT))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    path = Path(a.messages)
    if not path.exists():
        print(f"not found: {path}", file=sys.stderr)
        return 1

    me = name_key(a.me)
    if not me:
        print("--me must be a real name", file=sys.stderr)
        return 1

    try:
        rows = list(csv.DictReader(path.read_text(encoding=ENC, errors="replace").splitlines()))
    except Exception as exc:
        print(f"cannot read {path}: {exc}", file=sys.stderr)
        return 1

    people: dict[str, tuple[str, str]] = {}   # key -> (name, url)
    convos, self_only = set(), 0

    for r in rows:
        convos.add((r.get("CONVERSATION ID") or "").strip())
        # Both directions count. A conversation he received and replied to is
        # every bit as much "already contacted" as one he opened.
        pairs = [
            ((r.get("FROM") or "").strip(), (r.get("SENDER PROFILE URL") or "").strip()),
        ]
        names = [n.strip() for n in re.split(r"[;,]", r.get("TO") or "") if n.strip()]
        urls = [u.strip() for u in re.split(r"[;,\s]+", r.get("RECIPIENT PROFILE URLS") or "")
                if u.strip()]
        # Names and URLs are parallel lists only when the counts agree. When they
        # do not, keep the names and drop the mapping rather than pairing a person
        # with someone else's profile.
        if len(names) == len(urls):
            pairs += list(zip(names, urls))
        else:
            pairs += [(n, "") for n in names]

        for name, url in pairs:
            key = name_key(name) or name_key(slug_of(url))
            if not key:
                continue
            if key == me:
                self_only += 1
                continue
            prev = people.get(key)
            # Prefer the record that carries a profile URL.
            if prev is None or (not prev[1] and url):
                people[key] = (name or slug_of(url), url)

    out_path = Path(a.out)
    if not out_path.is_absolute():
        out_path = REPO / out_path

    print(f"messages     : {path}")
    print(f"rows         : {len(rows)}")
    print(f"conversations: {len(convos)}")
    print(f"self rows    : {self_only}  (dropped -- '{a.me}')")
    print(f"people       : {len(people)}  <- the exclusion set")
    print(f"with a URL   : {sum(1 for _, u in people.values() if u)}")

    if a.dry_run:
        print("\ndry run -- nothing written.")
        return 0

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Name", "URL"])
        for name, url in sorted(people.values(), key=lambda t: t[0].lower()):
            w.writerow([name, url])

    print(f"\nwrote {out_path}")
    print("Class A -- areas/primerica/*.csv is gitignored. Next:")
    print("  python bin/sop/import_warm_list.py <export>/Connections.csv \\")
    print(f"    --already-contacted {out_path.name and out_path} --dry-run --report")
    return 0


if __name__ == "__main__":
    sys.exit(main())
