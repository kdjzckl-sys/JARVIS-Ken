# -*- coding: utf-8 -*-
"""First-party job-board sweep + apply-URL drift check. Class C: no LLM, no keys.

Three modes:

    python bin/career/boards.py scan            # sweep every board for student-eligible roles
    python bin/career/boards.py verify          # re-check every apply_url on the board
    python bin/career/boards.py probe <tok>...  # test a candidate token before adding it

WHY THIS EXISTS. Hunter hand-fetched one first-party careers page at a time, and its most
repeated failure was link drift: six wrong apply URLs found in a single pass, and Dorm Room
Fund's application link silently moved and was carried wrong for five passes. `verify` is
the deterministic fix for that. `scan` is the sourcing half — Greenhouse/Ashby publish a
public JSON API per employer, so this reads Jane Street's own board rather than scraping it.

WHAT THIS IS NOT. A lead is not a verified role. ROLE-SPEC's five-field gate still applies:
employer, verbatim title, eligibility, dates, retrieved first-party URL. This tool supplies
the employer, the title and the URL. Eligibility and dates still need a human read of the
posting, because a title containing "Intern" says nothing about which class year it wants.

Python: C:\\Users\\lionelke\\AppData\\Local\\Python\\bin\\python.exe
"""

import argparse
import concurrent.futures as cf
import datetime as dt
import ipaddress
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
ROLES_DIR = os.path.join(REPO, "areas", "career", "roles")
OUT_DIR = os.path.join(REPO, "areas", "career", "leads")
CONFIG = os.path.join(HERE, "boards.json")
UA = {"User-Agent": "Mozilla/5.0 (compatible; jarvis-career/1.0)"}

# Board tokens are path components. A token with / ? # or .. reshapes the request.
TOKEN_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")

# Control, bidi and zero-width characters from third-party JSON. Stripped before anything
# is printed or written: the terminal read IS the human review step for what reaches the
# board, and ANSI/bidi can rewrite what that reviewer sees. Fourth place in this repo to
# need this (network-parse.mjs, revolver/guard.mjs, attach.py, here) — 2026-08-29 audit.
CTRL_RE = re.compile(
    "[\x00-\x08\x0b-\x1f\x7f-\x9f"
    "\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff\u00ad]")


class SsrfRefused(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Surface redirects as HTTPError so each hop can be re-validated before it is taken."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def clean(s, limit=200):
    """Neutralize untrusted text for a terminal and for the JSON we persist."""
    return CTRL_RE.sub("", (s or ""))[:limit]


def vet_public_url(url):
    """https only, and the resolved address must be publicly routable.

    Checking the hostname string is not enough — `evil.example` can resolve to 127.0.0.1.
    Every address the name resolves to is checked, so a multi-A-record split fails closed.
    """
    u = urllib.parse.urlsplit(url or "")
    if u.scheme != "https":
        raise SsrfRefused("scheme %r is not https" % (u.scheme or "(none)"))
    host = u.hostname
    if not host:
        raise SsrfRefused("no host")
    try:
        infos = socket.getaddrinfo(host, u.port or 443, proto=socket.IPPROTO_TCP)
    except Exception as e:
        raise SsrfRefused("cannot resolve %s (%s)" % (host, type(e).__name__))
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
                or ip.is_multicast or ip.is_unspecified):
            raise SsrfRefused("%s resolves to non-public %s" % (host, ip))
    return True

ENDPOINTS = {
    "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs",
    "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}",
    "lever": "https://api.lever.co/v0/postings/{}?mode=json",
}

# Titles worth surfacing for a rising sophomore. Deliberately WIDE — the filter's job is to
# cut the 500 senior-engineer rows, not to decide eligibility. That call needs the posting.
INCLUDE = re.compile(
    r"\b(intern|internship|campus|student|university|new\s?grad|graduate\s+program|"
    r"early\s+career|early\s+talent|fellow|fellowship|insight|spring\s+week|summer\s+analyst|"
    r"trainee|apprentice|co-?op|academy|scholar|freshman|sophomore|talent\s+community|"
    # 2026-10-09: Five Rings "LINK 2027: Software Development Intensive Program" (sophomores
    # only) sat live 7 weeks unseen because no word above matches it. Workshop-style
    # early-pipeline programs are named "intensive", "workshop", "micro-internship", "LINK".
    r"intensive|workshop|micro-?internship|link\s?20\d\d)\b",
    re.I,
)
# Titles that CONTAIN an include word but are senior roles or the wrong function entirely.
# Titles that CONTAIN an include word but are the wrong thing entirely. "Campus Recruiter"
# and "University Recruiter" are the sharpest trap here: they are recruiting STAFF jobs that
# match every student keyword, and three of them showed up under Jane Street on the first run.
EXCLUDE = re.compile(r"\b(recruiter|recruiting\s+(coordinator|manager)|talent\s+acquisition|"
                     r"intern(al)?\s+(audit|medicine)|senior|staff\s+engineer|principal|director|"
                     r"manager\b|head\s+of|vp\b|attending|physician)\b", re.I)


def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def normalize(kind, token, employer, payload):
    """Flatten each provider's shape into one row schema."""
    rows = []
    if kind == "greenhouse":
        for j in payload.get("jobs", []):
            rows.append({
                "employer": employer, "board": kind, "token": token,
                "title": clean(j.get("title", ""), 160),
                "location": clean((j.get("location") or {}).get("name", ""), 80),
                "url": j.get("absolute_url", ""),
                "updated": j.get("updated_at", ""),
            })
    elif kind == "ashby":
        for j in payload.get("jobs", []):
            rows.append({
                "employer": employer, "board": kind, "token": token,
                "title": clean(j.get("title", ""), 160),
                "location": clean(j.get("location", ""), 80),
                "url": j.get("jobUrl") or j.get("applyUrl") or "",
                "updated": j.get("publishedAt", ""),
            })
    elif kind == "lever":
        for j in payload:
            cat = j.get("categories") or {}
            rows.append({
                "employer": employer, "board": kind, "token": token,
                "title": clean(j.get("text", ""), 160),
                "location": clean(cat.get("location", ""), 80),
                "url": j.get("hostedUrl", ""),
                "updated": "",
            })
    return rows


def relevant(row):
    t = row["title"]
    return bool(INCLUDE.search(t)) and not EXCLUDE.search(t)


def us_ish(row):
    loc = (row.get("location") or "").lower()
    if not loc:
        return True  # unknown location is not grounds to drop it
    foreign = ["london", "amsterdam", "hong kong", "singapore", "sydney", "tokyo", "shanghai",
               "dublin", "paris", "berlin", "zurich", "toronto", "bangalore", "tel aviv",
               "mumbai", "seoul", "warsaw", "madrid", "milan", "sao paulo", "mexico city",
               "belgrade", "aarhus", "bristol", "montreal", "vancouver", "japan", "europe",
               "denmark", "netherlands", "india", "china", "brazil", "germany", "france",
               "united kingdom", "canada", "australia", "israel", "poland", "spain", "serbia"]
    return not any(f in loc for f in foreign)


def cmd_scan(args):
    cfg = json.load(open(CONFIG, encoding="utf-8"))
    tasks = [(k, tok, name) for k, d in cfg.items() if k in ENDPOINTS
             for tok, name in d.items()]
    bad = [t for t in tasks if not TOKEN_RE.match(t[1])]
    if bad:
        raise SystemExit("REFUSED: boards.json holds unsafe token(s): %s\n"
                         "A token is a URL path component; / ? # or .. reshapes the request."
                         % ", ".join(repr(t[1]) for t in bad))

    rows, failures = [], []

    def one(t):
        kind, tok, name = t
        try:
            return normalize(kind, tok, name, fetch_json(ENDPOINTS[kind].format(tok)))
        except Exception as e:
            failures.append((name, kind, tok, type(e).__name__))
            return []

    with cf.ThreadPoolExecutor(10) as ex:
        for r in ex.map(one, tasks):
            rows.extend(r)

    hits = [r for r in rows if relevant(r)]
    if not args.all_locations:
        hits = [r for r in hits if us_ish(r)]
    hits.sort(key=lambda r: (r["employer"], r["title"]))

    # Which of these are already tracked on the board? Never re-surface a killed role.
    known = known_urls()
    fresh = [r for r in hits if r["url"] not in known]

    os.makedirs(OUT_DIR, exist_ok=True)
    stamp = dt.date.today().isoformat()
    path = os.path.join(OUT_DIR, "%s-boards.json" % stamp)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"generated": stamp, "boards_swept": len(tasks),
                   "postings_seen": len(rows), "student_relevant": len(hits),
                   "not_yet_on_board": len(fresh), "rows": fresh}, fh, indent=2)

    print("BOARD SWEEP  %s" % stamp)
    print("%d boards -> %d postings -> %d student-relevant -> %d not yet on the board"
          % (len(tasks), len(rows), len(hits), len(fresh)))
    if failures:
        print("\nUNREACHABLE (reported, not silently dropped):")
        for name, kind, tok, err in failures:
            print("  %-28s %s/%s  %s" % (name, kind, tok, err))
    print()
    cur = None
    for r in fresh:
        if r["employer"] != cur:
            cur = r["employer"]
            print("== %s" % cur)
        print("   %-62s %s" % (r["title"][:62], r["location"][:34]))
        print("      %s" % r["url"])
    print("\nwrote %s" % path)
    print("\nThese are LEADS. ROLE-SPEC's five-field gate still applies — a title containing")
    print("'Intern' tells you nothing about which class year it wants. Read the posting.")
    return 0


def known_urls():
    """apply_url + source_urls already recorded on the board, so scan doesn't re-surface
    a role that was already killed or is already tracked."""
    urls = set()
    if not os.path.isdir(ROLES_DIR):
        return urls
    for fn in os.listdir(ROLES_DIR):
        if not fn.endswith(".md"):
            continue
        try:
            txt = open(os.path.join(ROLES_DIR, fn), encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        for m in re.finditer(r"https?://\S+", txt):
            urls.add(m.group(0).rstrip(">)\"',"))
    return urls


def cmd_verify(args):
    """Re-check every apply_url on the board. This is the link-drift killer."""
    if not os.path.isdir(ROLES_DIR):
        raise SystemExit("no roles dir: %s" % ROLES_DIR)

    targets = []
    for fn in sorted(os.listdir(ROLES_DIR)):
        if not fn.endswith(".md"):
            continue
        txt = open(os.path.join(ROLES_DIR, fn), encoding="utf-8", errors="replace").read()
        status = re.search(r"^status:\s*(\S+)", txt, re.M)
        status = status.group(1) if status else "?"
        if status in ("killed", "closed") and not args.include_closed:
            continue
        m = re.search(r"^apply_url:\s*(\S+)", txt, re.M)
        if m and m.group(1).startswith("http"):
            targets.append((fn, status, m.group(1)))

    def check(t):
        fn, status, url = t
        try:
            # SSRF gate. These URLs come out of roles/*.md, which hunter wrote from
            # web-sourced postings — untrusted by provenance. Before this check, any
            # apply_url could point at 127.0.0.1:3001/api/network (the unauthenticated
            # full-CRM endpoint on the 2026-07-29 ledger entry), 169.254.169.254, or the
            # loop dashboard on :8350, and urlopen would fetch it and print the outcome.
            # Redirects are followed manually so an ordinary external URL cannot 302 in.
            hops, cur = [], url
            for _ in range(5):
                vet_public_url(cur)
                req = urllib.request.Request(cur, headers=UA, method="GET")
                op = urllib.request.build_opener(NoRedirect)
                try:
                    with op.open(req, timeout=20) as r:
                        final = cur
                        moved = final.rstrip("/") != url.rstrip("/")
                        return (fn, status, url, r.status, final, moved)
                except urllib.error.HTTPError as e:
                    if e.code in (301, 302, 303, 307, 308):
                        loc = e.headers.get("Location") or ""
                        cur = urllib.parse.urljoin(cur, loc)
                        hops.append(cur)
                        continue
                    return (fn, status, url, e.code, "", False)
            return (fn, status, url, "TOO_MANY_REDIRECTS", hops[-1] if hops else "", True)
        except SsrfRefused as e:
            return (fn, status, url, "REFUSED_SSRF", str(e), False)
        except Exception as e:
            return (fn, status, url, type(e).__name__, "", False)

    print("APPLY-URL DRIFT CHECK  --  %d live roles\n" % len(targets))
    bad = 0
    ours = 0
    with cf.ThreadPoolExecutor(8) as ex:
        for fn, status, url, code, final, moved in ex.map(check, targets):
            ok = code == 200 and not moved
            # A refusal by OUR OWN gate is a fact about the URL we stored, not a
            # fact about the employer's page. Printing both as [FAIL] made 3 of
            # every 4 daily alarms noise: on 2026-09-08 all three Deutsche Bank
            # files had read FAIL for days, and the same URLs answered 200 over
            # https. A checker that cries wolf 3 times in 4 is one nobody reads.
            is_ours = str(code) == "REFUSED_SSRF"
            if not ok:
                if is_ours:
                    ours += 1
                else:
                    bad += 1
            tag = "ok  " if ok else ("OURS " if is_ours else ("MOVED" if moved else "FAIL "))
            print("[%s] %-44s %s" % (tag, fn[:44], code))
            if not ok:
                print("        was: %s" % url)
                if is_ours:
                    print("        why: %s" % final)
                    if url.startswith("http://"):
                        print("        fix: stored as http://. Re-check as https:// and, if that")
                        print("             answers, change apply_url in the role file. The gate is")
                        print("             right to refuse http; the stored URL is what is wrong.")
                if moved:
                    print("        now: %s" % final)
    print("\n%d of %d need attention." % (bad, len(targets)))
    print("A 403 is often a bot wall, not a dead link — open it in a real browser before")
    print("demoting anything. That distinction has bitten this board before.")
    return 1 if bad else 0


def cmd_probe(args):
    """Test candidate tokens before they go in boards.json."""
    for tok in args.tokens:
        if not TOKEN_RE.match(tok):
            print("  %-11s %-22s REFUSED (not a safe path component)" % ("-", tok[:22]))
            continue
        for kind, tmpl in ENDPOINTS.items():
            try:
                d = fetch_json(tmpl.format(tok), timeout=12)
                n = len(d.get("jobs", [])) if isinstance(d, dict) else len(d)
                print("  %-11s %-22s OK   %4d jobs" % (kind, tok, n))
            except urllib.error.HTTPError as e:
                print("  %-11s %-22s HTTP %s" % (kind, tok, e.code))
            except Exception as e:
                print("  %-11s %-22s %s" % (kind, tok, type(e).__name__))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scan", help="sweep boards for student-eligible roles")
    s.add_argument("--all-locations", action="store_true", help="keep non-US postings")
    s.set_defaults(fn=cmd_scan)

    v = sub.add_parser("verify", help="re-check every apply_url on the board")
    v.add_argument("--include-closed", action="store_true")
    v.set_defaults(fn=cmd_verify)

    p = sub.add_parser("probe", help="test candidate board tokens")
    p.add_argument("tokens", nargs="+")
    p.set_defaults(fn=cmd_probe)

    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
