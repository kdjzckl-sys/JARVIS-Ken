"""BrokerCheck firm lookup by NAME -> main office, phone, active reps. usage: py -3 -I bc_name.py "<name>" ..."""
import json
import sys
import time
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
H = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30))


for q in sys.argv[1:]:
    try:
        f = get("https://api.brokercheck.finra.org/search/firm?query=" + urllib.parse.quote(q)
                + "&filter=active=true&hl=true&nrows=3&start=0&wt=json")
        hits = f["hits"]["hits"]
        if not hits:
            print(f"{q} | NO ACTIVE HIT")
            continue
        for h in hits[:2]:
            src = h["_source"]
            addr = json.loads(src.get("firm_address_details") or "{}")
            off = addr.get("officeAddress", {})
            c = src.get("firm_source_id")
            i = get(f"https://api.brokercheck.finra.org/search/individual?firm={c}&hl=true&includePrevious=false&nrows=1&start=0&wt=json")
            print(f"{q} -> {c} | {src['firm_name']} | {src.get('firm_scope')} | {off.get('city')}, {off.get('state')} | "
                  f"phone {addr.get('businessPhoneNumber')} | branches {src.get('firm_branches_count')} | "
                  f"reps {i['hits']['total']} | disc {src.get('firm_disclosure_fl')}")
            time.sleep(0.5)
    except Exception as e:
        print(q, "ERR", e)
