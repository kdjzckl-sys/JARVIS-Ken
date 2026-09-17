# -*- coding: utf-8 -*-
"""Workday campus-requisition watcher. Class C: no LLM, no keys, no login.

    python bin/career/workday.py scan               # poll every watch, print what is live
    python bin/career/workday.py watch              # poll, diff against state, note NEW reqs to inbox.md
    python bin/career/workday.py show <watch-id>    # full posting body for one req (the human read)
    python bin/career/workday.py probe <tenant> [site]   # test a tenant/site before adding it

WHY THIS EXISTS. `areas/career/roles/santander-cib-sophomore-summer-analyst.md` says, of one
unauthenticated POST: "That single poll is the entire monitoring solution for this role."
It was written on 2026-09-17 and **nothing was polling.** The same file records why that
matters: Santander posted its 2027 junior IB requisition roughly FIVE WEEKS before its own
published window opened. A published month is a hint, not a starting gun.

The banks are not on Greenhouse or Ashby, so `boards.py` cannot see them. They are on
Workday, which publishes a public CXS JSON endpoint per tenant. This reads it.

WHAT THIS IS NOT. A hit is not a verified role. ROLE-SPEC's five-field gate still applies:
employer, verbatim title, eligibility, dates, retrieved first-party URL. This supplies the
employer, the verbatim title, the posting date and the URL. **Eligibility still needs a
human read of the body** — `show` exists for exactly that — because a title containing
"Sophomore" says nothing about which graduation years it accepts.

Python: C:\\Users\\lionelke\\AppData\\Local\\Python\\bin\\python.exe
"""

import argparse
import datetime as dt
import html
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
CONFIG = os.path.join(HERE, "workday.json")
STATE = os.path.join(REPO, "areas", "career", "leads", "workday-state.json")
INBOX = os.path.join(REPO, "inbox.md")

UA = {
    "User-Agent": "Mozilla/5.0 (compatible; jarvis-career/1.0)",
    "Accept": "application/json",
    "Content-Type": "application/json",
}

# Tenant and site are PATH COMPONENTS. A value containing / ? # or .. reshapes the request
# into a different host path entirely — same guard boards.py puts on board tokens.
TOKEN_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")

# Workday serves each tenant from a numbered pod: <tenant>.wd1..wd103.myworkdayjobs.com.
HOST_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,62}\.wd\d{1,3}\.myworkdayjobs\.com$")

# Control, bidi and zero-width characters from third-party JSON. Stripped before anything is
# printed or written: the terminal read IS the human review step, and ANSI/bidi can rewrite
# what that reviewer sees. Fifth place in this repo to need this.
CTRL_RE = re.compile(
    "[\x00-\x08\x0b-\x1f\x7f-\x9f"
    "\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff\u00ad]")

TAG_RE = re.compile(r"<[^>]+>")


class Refused(Exception):
    pass


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Surface redirects as HTTPError rather than following them blind."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def clean(s, limit=300):
    return CTRL_RE.sub("", (s or ""))[:limit]


def vet_host(host):
    """Must be a Workday pod hostname AND resolve only to publicly routable addresses.

    Checking the name is not enough — a name can resolve to 127.0.0.1. Every address it
    resolves to is checked, so a split A-record fails closed.
    """
    if not host or not HOST_RE.match(host):
        raise Refused("host %r is not a Workday pod hostname" % host)
    try:
        infos = socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)
    except Exception as e:
        raise Refused("cannot resolve %s (%s)" % (host, type(e).__name__))
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved
                or ip.is_multicast or ip.is_unspecified):
            raise Refused("%s resolves to non-public %s" % (host, ip))
    return True


def post_json(url, body, timeout=25):
    vet_host(urllib.parse.urlsplit(url).hostname)
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=UA, method="POST")
    opener = urllib.request.build_opener(NoRedirect)
    with opener.open(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def get_json(url, timeout=25):
    vet_host(urllib.parse.urlsplit(url).hostname)
    req = urllib.request.Request(url, headers=UA)
    opener = urllib.request.build_opener(NoRedirect)
    with opener.open(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def base(tenant, site, pod):
    for name, val in (("tenant", tenant), ("site", site)):
        if not TOKEN_RE.match(val or ""):
            raise Refused("%s %r is not a safe path component" % (name, val))
    if not re.match(r"^wd\d{1,3}$", pod or ""):
        raise Refused("pod %r is not wd<N>" % pod)
    return "https://%s.%s.myworkdayjobs.com" % (tenant, pod)


def search(w, limit=20):
    """One unauthenticated POST. Returns the normalized rows for this watch."""
    b = base(w["tenant"], w["site"], w.get("pod", "wd3"))
    url = "%s/wday/cxs/%s/%s/jobs" % (b, w["tenant"], w["site"])
    payload = post_json(url, {
        "appliedFacets": w.get("facets", {}),
        "limit": limit,
        "offset": 0,
        "searchText": w.get("searchText", ""),
    })
    rows = []
    for p in payload.get("jobPostings", []):
        path = p.get("externalPath") or ""
        rows.append({
            "watch": w["id"],
            "employer": w.get("employer", w["tenant"]),
            "title": clean(p.get("title", ""), 160),
            "location": clean(p.get("locationsText", ""), 100),
            "posted": clean(p.get("postedOn", ""), 40),
            "req": clean((path.rsplit("_", 1) + [""])[1], 40),
            "path": clean(path, 300),
            "url": "%s/en-US/%s%s" % (b, w["site"], path),
            "cxs": "%s/wday/cxs/%s/%s%s" % (b, w["tenant"], w["site"], path),
        })
    return int(payload.get("total", len(rows))), rows


def load(path, default):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception:
        return default


def watches(cfg, only=None):
    out = [w for w in cfg.get("watches", []) if not w.get("paused")]
    if only:
        out = [w for w in out if w["id"] == only]
    return out


# --------------------------------------------------------------------- commands

def cmd_scan(a):
    cfg = load(CONFIG, {})
    ws = watches(cfg, a.rest[0] if a.rest else None)
    if not ws:
        print("no watches configured in %s" % CONFIG)
        return 1
    rc = 0
    for w in ws:
        try:
            total, rows = search(w)
        except (Refused, urllib.error.URLError, urllib.error.HTTPError, ValueError) as e:
            print("  %-28s ERROR  %s: %s" % (w["id"], type(e).__name__, clean(str(e), 120)))
            rc = 1
            continue
        print("  %-28s total %-4d  %s" % (w["id"], total, w.get("note", "")))
        for r in rows:
            print("      - %s | %s | %s | %s" % (r["title"], r["location"], r["posted"], r["req"]))
    return rc


def cmd_watch(a):
    """Poll, diff against last state, and note only what is NEW. Idempotent.

    Two things this gets right that a naive diff does not:

    1. **Dedupe is GLOBAL, not per-watch.** Overlapping search terms are the whole design —
       'Sophomore' would have missed Santander's 2027 Summer Associate req, so '2027' is
       watched too. One requisition matching three watches is still ONE line in the inbox.
    2. **A watch's FIRST run seeds silently.** On first contact every live req is "new",
       including ones posted 30+ days ago. Noting them would bury the one thing this tool
       exists to catch under a backlog it had no part in finding.
    """
    cfg = load(CONFIG, {})
    state = load(STATE, {})
    ws = watches(cfg, a.rest[0] if a.rest else None)
    today = dt.date.today().isoformat()
    new_rows, errors, seeded = [], [], []

    # Every req id this state file has ever seen, under any watch.
    known = {r for v in state.values() for r in v.get("seen", [])}

    for w in ws:
        try:
            _total, rows = search(w)
        except (Refused, urllib.error.URLError, urllib.error.HTTPError, ValueError) as e:
            errors.append((w["id"], "%s: %s" % (type(e).__name__, clean(str(e), 120))))
            continue
        first_run = w["id"] not in state
        ids = {r["req"] for r in rows if r["req"]}
        if first_run:
            seeded.append((w["id"], len(ids)))
        else:
            for r in rows:
                if r["req"] and r["req"] not in known:
                    new_rows.append(r)
                    known.add(r["req"])   # a req matching 3 watches is noted once
        known |= ids
        state[w["id"]] = {
            "seen": sorted(set(state.get(w["id"], {}).get("seen", [])) | ids),
            "last_polled": today,
            "last_count": len(rows),
        }

    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=1, sort_keys=True)

    # An error is NOT a zero. A tenant that 404s must never look like "nothing posted".
    for wid, msg in errors:
        print("  ERROR  %-24s %s" % (wid, msg))
    for wid, n in seeded:
        print("  SEEDED %-24s %d existing req(s) recorded, not noted (first run)" % (wid, n))

    if not new_rows:
        print("  no new requisitions across %d watch(es). state: %s"
              % (len(ws) - len(errors), STATE))
        return 1 if errors else 0

    lines = []
    for r in new_rows:
        print("  NEW  %s | %s | %s | %s" % (r["employer"], r["title"], r["location"], r["posted"]))
        lines.append(
            "- [career/roles] NEW WORKDAY REQ — **%s: %s** (%s, %s, req %s). Watch `%s`. "
            "Body not yet read — eligibility and class year still need a human read: "
            "`python bin/career/workday.py show %s`. %s (%s)"
            % (r["employer"], r["title"], r["location"], r["posted"], r["req"],
               r["watch"], r["watch"], r["url"], today))
    with open(INBOX, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("  %d new req(s) noted to inbox.md" % len(new_rows))
    return 0


def cmd_show(a):
    """Full posting body — this is the human read the gate requires."""
    if not a.rest:
        print("usage: workday.py show <watch-id> [req-substring]")
        return 2
    cfg = load(CONFIG, {})
    ws = watches(cfg, a.rest[0])
    if not ws:
        print("no such watch: %s" % a.rest[0])
        return 2
    needle = a.rest[1].lower() if len(a.rest) > 1 else ""
    _total, rows = search(ws[0])
    for r in rows:
        if needle and needle not in (r["title"] + r["req"]).lower():
            continue
        d = get_json(r["cxs"]).get("jobPostingInfo", {}) or {}
        body = html.unescape(TAG_RE.sub(" ", d.get("jobDescription", "") or ""))
        body = re.sub(r"\s{2,}", " ", CTRL_RE.sub("", body)).strip()
        print("=" * 78)
        print("%s" % clean(d.get("title", r["title"]), 160))
        print("  posted   : %s   start: %s   end: %s"
              % (clean(d.get("postedOn", ""), 40), clean(d.get("startDate", ""), 20),
                 clean(d.get("endDate", ""), 20)))
        print("  location : %s" % clean(d.get("location", r["location"]), 120))
        print("  url      : %s" % r["url"])
        print("-" * 78)
        print(body[:6000])
        print()
    return 0


def cmd_probe(a):
    """Does this tenant/site exist? A wrong site 404s silently and looks like 'no openings'."""
    if not a.rest:
        print("usage: workday.py probe <tenant> [site] [pod]")
        return 2
    tenant = a.rest[0]
    sites = [a.rest[1]] if len(a.rest) > 1 else [
        "External", "Careers", tenant.capitalize() + "Careers", tenant.capitalize()]
    pods = [a.rest[2]] if len(a.rest) > 2 else ["wd1", "wd3", "wd5", "wd103"]
    hit = 1
    for pod in pods:
        for site in sites:
            w = {"id": "probe", "tenant": tenant, "site": site, "pod": pod, "searchText": ""}
            try:
                total, _ = search(w, limit=1)
            except Exception as e:
                print("  %-6s %-24s  --  %s" % (pod, site, type(e).__name__))
                continue
            print("  %-6s %-24s  OK  total %d" % (pod, site, total))
            hit = 0
    return hit


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=["scan", "watch", "show", "probe"])
    ap.add_argument("rest", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    return {"scan": cmd_scan, "watch": cmd_watch,
            "show": cmd_show, "probe": cmd_probe}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
