#!/usr/bin/env python3
"""
Match Crawlee-harvested addresses to each lead's named decision-maker. Class C, no LLM.

An address is accepted only if it was READ on the firm's own page (harvest.mjs records the
URL) AND it ties to the DM by one of three rules, strongest first:
  name      local part carries the DM's last name (jsmith, john.smith, smithj, johnsmith)
  first+ctx local part is the DM's first name AND the DM's last name sits in the same block
  inbox+ctx a non-role firm inbox (e.g. doublecrealty@aol.com) printed in the same block as
            the DM's full name, mailto/Cloudflare links only (tight block context)
Role inboxes (info@, office@ ...) never match: Kenneth asked for decision-makers.
Accepted rows are written to the bosch sidecar as confidence "verified" with the page URL,
which is the only tier allowed to route. deals.json is never touched.

USAGE
  python bin/enrich/crawlee/match.py SEEDS.json HARVEST.jsonl OUT.json [--write-sidecar]
"""
from __future__ import annotations

import collections
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
sys.path.insert(0, str(ROOT / "bin" / "enrich" / "crawlee"))
import phones  # noqa: E402
from seeds import ROLE  # noqa: E402

FREE = {"gmail.com", "yahoo.com", "aol.com", "outlook.com", "hotmail.com", "icloud.com", "msn.com",
        "verizon.net", "optonline.net", "comcast.net", "me.com", "live.com", "att.net", "optimum.net"}
SUFFIX = {"jr", "sr", "ii", "iii", "iv", "esq", "cfa", "asa", "cpa", "mba", "dr", "phd", "md", "ctp", "cpm", "gri", "crs", "abr"}
GENERIC_SUFFIX = {"realestate", "realty", "homes", "group", "re", "nj", "ny", "broker", "team", "sells", "sold", "law", "cpa", "esq"}
STOP = {"inc", "llc", "the", "group", "realty", "real", "estate", "co", "company", "corp", "agency", "and",
        "of", "properties", "property", "management", "llp", "pc", "partners", "associates"}


def fold(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def name_parts(dm: str):
    s = fold(dm)
    nick = re.findall(r"[(\"'‘’]([a-z.]+)[)\"'‘’]", s)
    s = re.sub(r"\([^)]*\)|\"[^\"]*\"|'[^']*'", " ", s)
    toks = [t for t in re.split(r"[^a-z]+", s) if t and t not in SUFFIX]
    toks = [t for t in toks if len(t) > 1]
    if len(toks) < 2:
        return [], []
    firsts = [toks[0]] + [re.sub(r"[^a-z]", "", n) for n in nick if len(n) > 1]
    paren = re.findall(r"\(([a-z. ]+)\)", fold(dm))
    for p in paren:
        w = [t for t in re.split(r"[^a-z]+", p) if len(t) > 2]
        if w:
            firsts.append(w[0])
    lasts = [t for t in toks[1:] if len(t) >= 3]
    return list(dict.fromkeys(firsts)), lasts[-2:] if lasts else []


def rule_for(email: str, ctx: str, via: str, firsts, lasts, firm_tokens):
    local = email.split("@")[0]
    L = re.sub(r"[^a-z]", "", local.lower())
    c = fold(ctx or "")
    if not L or ROLE.match(local) or ROLE.match(L):
        return None
    if not re.match(r"[a-z]", local.lower()):
        return None  # text extraction glued a phone number onto it; the address is not trustworthy
    for last in lasts:
        if len(last) >= 4 and last in L:
            # The part before the surname must be THIS person's first name or initial (+ middle
            # initial). In family firms the surname alone matches relatives: johnddefelice@ is
            # not Carol DeFelice, darline.tafur@ is not Fernando Tafur.
            i = L.find(last)
            pre, suf = L[:i], L[i + len(last):]
            pre_ok = pre == "" or any(pre in (f, f[0]) or (len(pre) == len(f) + 1 and pre.startswith(f))
                                      or (len(pre) == 2 and pre[0] == f[0]) for f in firsts)
            suf_ok = suf == "" or bool(pre) or any(suf in (f, f[0]) for f in firsts) or suf in GENERIC_SUFFIX
            if pre_ok and suf_ok:
                return "name"
            continue
        if len(last) == 3 and any(L in (f[0] + last, f + last, last + f[0]) for f in firsts):
            return "name"
    for f in firsts:
        if len(f) >= 3 and L == f and any(last in c for last in lasts):
            return "first+ctx"
    if via in ("mailto", "cloudflare") and firsts and lasts:
        full = any(f in c for f in firsts) and any(last in c for last in lasts)
        if full and any(t in L for t in firm_tokens):
            return "inbox+ctx"
    return None


def main() -> int:
    seeds_p, harvest_p, out_p = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    write = "--write-sidecar" in sys.argv
    seeds = {s["lead_id"]: s for s in json.loads(seeds_p.read_text(encoding="utf-8"))}
    rows = collections.defaultdict(list)
    pages = collections.Counter()
    for line in harvest_p.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        if r.get("type") == "email":
            rows[r["lead_id"]].append(r)
        elif r.get("type") == "page":
            pages[r["lead_id"]] += 1
    rank = {"name": 0, "first+ctx": 1, "inbox+ctx": 2}
    matches, stats = [], collections.Counter()
    for lid, s in seeds.items():
        if not pages[lid]:
            stats["site_unreachable"] += 1
            continue
        firsts, lasts = name_parts(s["dm"])
        # refetch seeds carry exact `pages` instead of `roots`; their hosts are the firm's hosts
        hosts = {phones.host_of(r) for r in (s.get("roots") or s.get("pages") or [])}
        firm_tokens = [t for t in re.split(r"[^a-z]+", fold(s["title"])) if len(t) >= 4 and t not in STOP]
        best = None
        any_email = False
        for r in rows.get(lid, []):
            e = r["email"].lower()
            dom = e.split("@")[-1]
            own = any(dom == h or dom.endswith("." + h) or h.endswith("." + dom) for h in hosts)
            if not (own or dom in FREE):
                continue
            any_email = True
            rule = rule_for(e, r.get("ctx", ""), r.get("via", ""), firsts, lasts, firm_tokens)
            if not rule:
                continue
            key = (rank[rule], 0 if r.get("via") in ("mailto", "cloudflare") else 1, 0 if own else 1)
            if best is None or key < best[0]:
                best = (key, dict(lead_id=lid, title=s["title"], dm=s["dm"], email=e, page=r["url"], via=r.get("via"), rule=rule))
        if best:
            matches.append(best[1])
            stats["matched_" + best[1]["rule"]] += 1
        elif any_email:
            stats["emails_but_no_dm_match"] += 1
        else:
            stats["no_email_on_site"] += 1
    out_p.write_text(json.dumps(matches, indent=1, ensure_ascii=False), encoding="utf-8")
    stats["matched_total"] = len(matches)
    stats["seeds"] = len(seeds)
    print(json.dumps(dict(stats)))
    if write and matches:
        doc = phones.load_json(phones.SIDECAR, {"leads": {}})
        leads = doc.setdefault("leads", {})
        n = 0
        for m in matches:
            ent = leads.setdefault(m["lead_id"], {"attempts": 0, "channels": {}})
            ch = ent.setdefault("channels", {})
            cur = ch.get("email") or {}
            if cur.get("confidence") == "verified":
                continue
            ch["email"] = {
                "value": m["email"],
                "confidence": "verified",
                "method": f"read on the firm's own page by Crawlee ({m['via']}), tied to {m['dm']} by rule '{m['rule']}'",
                "sources": [m["page"]],
                "harvested_by": "bin/enrich/crawlee/harvest.mjs",
                "harvested_on": date.today().isoformat(),
            }
            ent["last_run"] = date.today().isoformat()
            n += 1
        phones.save_sidecar(doc)
        print(f"sidecar: wrote {n} verified emails")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
