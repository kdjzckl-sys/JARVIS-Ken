#!/usr/bin/env python3
"""
Find firm sites for decision-maker leads that have NO known URL, so harvest.mjs can crawl them.
Class C, no LLM, no search engine. Reuses discover.discover_site (domain guesses from the firm's
own name, believed ONLY if the page proves it is that firm: host still the guess AND every
distinctive name token in the page text). Unproven guesses are dropped, never seeded.

USAGE
  python bin/enrich/crawlee/discover_seeds.py OUT.json [--skip-drafted DRAFTS.json] [--workers 8]
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import sys
import warnings
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "bin" / "enrich"))
sys.path.insert(0, str(ROOT / "bin" / "enrich" / "crawlee"))
warnings.filterwarnings("ignore")
import requests  # noqa: E402
import discover  # noqa: E402
import phones  # noqa: E402
import seeds as sd  # noqa: E402


def main() -> int:
    out = Path(sys.argv[1])
    workers = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 8
    skip = set()
    if "--skip-drafted" in sys.argv:
        p = Path(sys.argv[sys.argv.index("--skip-drafted") + 1])
        skip = {d["lead_id"] for d in json.loads(p.read_text(encoding="utf-8"))["drafts"]}
    deals = phones.load_json(ROOT / "areas/auctus/lambo/deals.json", {}).get("deals", [])
    side = phones.load_json(ROOT / "areas/auctus/enrich/channels.json", {}).get("leads", {})
    pool = [x for x in deals
            if x.get("stage") in ("sourced", "contacted")
            and not (x.get("qual") or {}).get("disqualified")
            and not str(x.get("source") or "").startswith("enterprise:")
            and x["id"] not in skip
            and not sd.AWARENESS.search(x.get("notes") or "")]
    blocked = phones.shared_hosts(pool)
    todo = []
    for x in pool:
        name = sd.dm_name(x.get("subtitle", ""))
        if not sd.is_person(name) or not sd.needs_email(x, side):
            continue
        urls = phones.candidate_urls(x, blocked)
        urls += (((side.get(x["id"]) or {}).get("channels") or {}).get("phone") or {}).get("sources") or []
        ok = [u for u in urls if urlparse(u).netloc and not phones.is_directory(urlparse(u).netloc)
              and phones.host_of(u) not in blocked]
        if not ok:
            todo.append((x, name))

    def work(item):
        x, name = item
        s = requests.Session()
        s.headers["User-Agent"] = phones.UA
        try:
            url, _html, _n = discover.discover_site(x, s, 0.2)
        except Exception:
            url = None
        if not url:
            return None
        p = urlparse(url)
        return {"lead_id": x["id"], "title": x["title"], "dm": name,
                "roots": [f"https://{p.netloc.lower()}"], "discovered_from": url}

    found = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for r in ex.map(work, todo):
            if r:
                found.append(r)
    out.write_text(json.dumps(found, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"no_site_leads": len(todo), "site_proven": len(found)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
