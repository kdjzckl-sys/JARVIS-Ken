import json, sys, urllib.request, urllib.parse
H={"User-Agent":"Mozilla/5.0"}
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=30))
for n in sys.argv[1:]:
    try:
        f=get("https://api.brokercheck.finra.org/search/firm?query="+urllib.parse.quote(n)+"&filter=active=true&hl=true&nrows=3&start=0&wt=json")
        for h in f["hits"]["hits"][:2]:
            s=h["_source"]; a=json.loads(s.get("firm_address_details") or "{}"); o=a.get("officeAddress",{})
            crd=s.get("firm_source_id")
            i=get(f"https://api.brokercheck.finra.org/search/individual?firm={crd}&filter=active=true&nrows=1&wt=json")
            print(n,"|",s["firm_name"],crd,"|",o.get("city"),o.get("state"),"|",a.get("businessPhoneNumber"),"| reps",i["hits"]["total"],"| br",s.get("firm_branches_count"))
    except Exception as e: print(n,"ERR",e)
