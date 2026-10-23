import json, sys, urllib.request

CRDS = sys.argv[1:]
H = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30))


for c in CRDS:
    try:
        f = get(f"https://api.brokercheck.finra.org/search/firm?query={c}&hl=true&nrows=1&start=0&wt=json")
        src = f["hits"]["hits"][0]["_source"]
        addr = json.loads(src.get("firm_address_details") or "{}")
        off = addr.get("officeAddress", {})
        i = get(f"https://api.brokercheck.finra.org/search/individual?firm={c}&hl=true&includePrevious=false&nrows=1&start=0&wt=json")
        print(f"{c} | {src['firm_name']} | {src['firm_scope']} | {off.get('city')}, {off.get('state')} | "
              f"phone {addr.get('businessPhoneNumber')} | branches {src.get('firm_branches_count')} | "
              f"active reps {i['hits']['total']} | disclosures {src.get('firm_disclosure_fl')}")
    except Exception as e:
        print(c, "ERR", e)
