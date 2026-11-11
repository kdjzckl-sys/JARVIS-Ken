#!/usr/bin/env python3
"""
Find decision-makers we did NOT have, from pages harvest.mjs already read. Class C, no LLM.

match.py only accepts the DM already on the lead. Many firm sites publish a DIFFERENT
decision-maker (co-owner, president, COO, managing partner) with their own address. This
accepts an address only when ALL of these hold on the firm's own page:
  1. a person's name sits in the same block as the address,
  2. the address's local part ties to THAT name (surname with their first name/initial
     before it, or first name alone in a tight mailto/Cloudflare block),
  3. a decision-maker title sits right next to that name (owner, broker of record,
     president, CEO, founder, managing partner/member, COO, CFO, director of operations).
Role inboxes never qualify. Agents/associates without a DM title never qualify.

USAGE
  python bin/enrich/crawlee/titled.py SEEDS.json HARVEST.jsonl SKIP_MATCHES.json OUT.json
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
sys.path.insert(0, str(ROOT / "bin" / "enrich" / "crawlee"))
import phones  # noqa: E402
from seeds import ROLE  # noqa: E402
from match import FREE, fold  # noqa: E402

NAME = re.compile(r"\b([A-Z][a-z]{1,15}(?:\s+[A-Z]\.)?(?:\s+(?:[A-Z][a-z]+[A-Z]?[a-z']*|[A-Z][a-z]*-[A-Z][a-z]+)){1,2})\b")
TITLE = re.compile(
    r"broker\s*/\s*owner|broker[- ]owner|owner\s*/\s*broker|broker of record|principal broker|managing broker|"
    r"\bowner\b|co-?owner|(?<!vice )(?<!vice-)\bpresident\b|\bceo\b|chief executive|founder|co-?founder|managing partner|managing member|"
    r"\bcoo\b|chief operating|\bcfo\b|chief financial|director of operations|vp,? operations|vice president of operations|"
    r"\bprincipal\b|managing director|chief administrative", re.I)
NOT_DM = re.compile(r"vice president of sales|sales associate|salesperson|assistant to|executive assistant|"
                    r"\bpresident'?s club|presidents circle|chairman'?s circle", re.I)
RANK = [(re.compile(r"owner|broker of record|principal broker|president|\bceo\b|chief executive|founder|managing partner|managing member", re.I), 0),
        (re.compile(r"\bcoo\b|chief operating|\bcfo\b|chief financial|director of operations|operations|chief administrative|managing broker", re.I), 1),
        (re.compile(r".", re.I), 2)]
NOT_NAMES = {"real", "estate", "realty", "group", "inc", "llc", "the", "our", "team", "contact", "office", "about",
             "home", "homes", "property", "properties", "title", "agency", "new", "york", "jersey", "street", "avenue",
             "suite", "broker", "owner", "president", "sales", "associate", "licensed", "email", "phone", "call",
             "meet", "view", "read", "more", "bio", "profile", "mortgage", "insurance", "capital", "partners"}


def tie(local: str, first: str, last: str, tight: bool) -> bool:
    L = re.sub(r"[^a-z]", "", local.lower())
    if not L or len(last) < 3:
        return False
    i = L.find(last)
    if i >= 0 and len(last) >= 4:
        pre, suf = L[:i], L[i + len(last):]
        if pre in ("", first, first[0]) or (len(pre) == 2 and pre[0] == first[0]):
            return suf in ("", first, first[0]) or bool(pre)
    if len(last) == 3 and L in (first[0] + last, first + last, last + first[0]):
        return True
    return tight and len(first) >= 3 and L == first


def main() -> int:
    seeds = {s["lead_id"]: s for s in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))}
    skip = {m["lead_id"] for m in json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))}
    out_p = Path(sys.argv[4])
    best = {}
    for line in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if r.get("type") != "email" or r["lead_id"] in skip or r["lead_id"] not in seeds:
            continue
        e = r["email"].lower()
        local, dom = e.split("@", 1)
        if not re.match(r"[a-z]", local) or ROLE.match(local) or ROLE.match(re.sub(r"[^a-z]", "", local)):
            continue
        s = seeds[r["lead_id"]]
        hosts = {phones.host_of(x) for x in s["roots"]}
        if not (dom in FREE or any(dom == h or dom.endswith("." + h) or h.endswith("." + dom) for h in hosts)):
            continue
        ctx = r.get("ctx") or ""
        if not ctx:
            continue
        tight = r.get("via") in ("mailto", "cloudflare")
        epos = ctx.lower().find(e) if not tight else -1
        for nm in NAME.finditer(ctx):
            toks = [t for t in re.split(r"\s+", nm.group(1)) if not re.fullmatch(r"[A-Z]\.", t)]
            if len(toks) < 2 or any(t.lower() in NOT_NAMES for t in toks):
                continue
            first, last = fold(toks[0]), fold(re.sub(r"[^A-Za-z]", "", toks[-1]))
            if not tie(local, first, last, tight):
                continue
            if epos >= 0 and abs(nm.start() - epos) > 140:
                continue
            # The title must belong to THIS name: right after it (within 40 chars, before any other
            # capitalised full name) or immediately before it. A wider window attributed a colleague's
            # "Vice President" to Peter Conzola at DFW Capital (2026-11-11).
            after = ctx[nm.end(): nm.end() + 40]
            other = NAME.search(after)
            if other:
                after = after[: other.start()]
            before = ctx[max(0, nm.start() - 30): nm.start()]
            win = before + " " + nm.group(1) + " " + after
            t = TITLE.search(after) or TITLE.search(before)
            if not t or NOT_DM.search(win) or re.search(r"vice[\s-]+president", win, re.I) and not re.search(r"operations", win, re.I):
                continue
            rank = next(k for rx, k in RANK if rx.search(t.group(0)))
            known = fold(s.get("dm") or "")
            if known and first in known and last in known:
                continue
            key = (rank, 0 if tight else 1)
            cand = dict(lead_id=r["lead_id"], firm=s["title"], person=" ".join(toks), role=t.group(0).strip(),
                        email=e, page=r["url"], via=r.get("via"), known_dm=s.get("dm") or "", snippet=win.strip()[:200])
            if r["lead_id"] not in best or key < best[r["lead_id"]][0]:
                best[r["lead_id"]] = (key, cand)
    rows = [v[1] for v in best.values()]
    out_p.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"found": len(rows), "by_role": collections.Counter(x["role"].lower() for x in rows).most_common(8)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
