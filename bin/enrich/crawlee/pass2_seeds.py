#!/usr/bin/env python3
"""
Pass-2 seeds for the Crawlee lane. Class C. Two pools pass 1 left on the table:
  A. leads with NO named decision-maker but a firm site (titled.py finds the owner on the page)
  B. named-DM leads whose pass-1 crawl reached the site but found no DM address
Run harvest.mjs with DEEP=1 on the output so /contact, /about, /team, /agents are hit directly.

USAGE
  python bin/enrich/crawlee/pass2_seeds.py PASS1_SEEDS.json PASS1_MATCHES.json OUT.json [--skip-drafted A.json B.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
sys.path.insert(0, str(ROOT / "bin" / "enrich" / "crawlee"))
import phones  # noqa: E402
import seeds as sd  # noqa: E402


def main() -> int:
    p1 = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    matched = {m["lead_id"] for m in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))}
    out = Path(sys.argv[3])
    skip = set(matched)
    if "--skip-drafted" in sys.argv:
        for p in sys.argv[sys.argv.index("--skip-drafted") + 1:]:
            skip |= {d["lead_id"] for d in json.loads(Path(p).read_text(encoding="utf-8"))["drafts"]}
    pool_b = [dict(s, pool="B") for s in p1 if s["lead_id"] not in skip]
    deals = phones.load_json(ROOT / "areas/auctus/lambo/deals.json", {}).get("deals", [])
    side = phones.load_json(ROOT / "areas/auctus/enrich/channels.json", {}).get("leads", {})
    pool = [x for x in deals
            if x.get("stage") in ("sourced", "contacted")
            and not (x.get("qual") or {}).get("disqualified")
            and not str(x.get("source") or "").startswith("enterprise:")
            and x["id"] not in skip
            and not sd.AWARENESS.search(x.get("notes") or "")]
    blocked = phones.shared_hosts(pool)
    pool_a = []
    for x in pool:
        if sd.is_person(sd.dm_name(x.get("subtitle", ""))):
            continue
        roots = []
        urls = phones.candidate_urls(x, blocked)
        urls += (((side.get(x["id"]) or {}).get("channels") or {}).get("phone") or {}).get("sources") or []
        for u in urls:
            p = urlparse(u)
            if not p.netloc or phones.is_directory(p.netloc) or phones.host_of(u) in blocked:
                continue
            r = f"https://{p.netloc.lower()}"
            if sd.HOST_OK.fullmatch(r) and r not in roots:
                roots.append(r)
        if roots:
            pool_a.append({"lead_id": x["id"], "title": x["title"], "dm": "", "roots": roots[:1], "pool": "A"})
    seeds = pool_a + pool_b
    out.write_text(json.dumps(seeds, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"pool_A_no_dm_with_site": len(pool_a), "pool_B_dm_no_email": len(pool_b), "total": len(seeds)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
