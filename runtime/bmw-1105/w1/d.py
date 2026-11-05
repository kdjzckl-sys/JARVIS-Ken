import json,sys,urllib.request
H={"User-Agent":"Mozilla/5.0"}
for c in sys.argv[1:]:
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request("https://api.brokercheck.finra.org/search/firm/"+c+"?hl=true&nrows=12&start=0&wt=json",headers=H),timeout=30))
        s=r["hits"]["hits"][0]["_source"]
        con=json.loads(s["content"]) if "content" in s else s
        print(c,s.get("firm_name"),list(con.keys())[:15])
        for k in ("basicInformation","firmAddressDetails"):
            pass
        bi=con.get("basicInformation",{})
        print(" web:",bi.get("firmWebsite") if bi else None, "| other:", json.dumps(con.get("registrations",""))[:0])
        print(" ",json.dumps(con.get("directOwners",con.get("executiveOfficers","")))[:600])
    except Exception as e: print(c,"ERR",e)
