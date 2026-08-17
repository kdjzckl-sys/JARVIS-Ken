import re, sys, time, json
import requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept":"text/html,application/xhtml+xml"}
IDS={
 "Upper Saddle River (Bergen)":"12199576","Lodi (Bergen)":"13617905","Paramus (Bergen)":"8540928",
 "Old Tappan (Bergen)":"11278586","Cresskill (Bergen)":"41836408","Northvale (Bergen)":"12515174",
 "Maywood (Bergen)":"10328648","Maplewood (Essex)":"9420420","Passaic City (Passaic)":"8635232",
 "Union Twp (Union)":"37570628","Edison (Middlesex)":"34710550","Middlesex Boro (Middlesex)":"10334637",
 "Eatontown (Monmouth)":"7639663","Wayne (Passaic)":"7671530","Edgewater (Bergen)":"14392352",
}
s=requests.Session(); s.headers.update(UA)
out={}
for name,cid in IDS.items():
    try:
        r=s.get("https://ecode360.com/%s"%cid,timeout=45)
        h=r.text
        code=re.search(r'href="/([A-Z]{2}\d{4})/laws"',h)
        code=code.group(1) if code else None
        txt=re.sub(r'<[^>]+>',' ',re.sub(r'<script.*?</script>','',h,flags=re.S))
        txt=txt.replace('&nbsp;',' ')
        dates=re.findall(r'((?:Amended|Adopted|amended|adopted)\s+\d{1,2}-\d{1,2}-(?:20\d\d)\s+by\s+Ord\.?\s*No\.?\s*[\w\-\.]+)',txt)
        recent=[d for d in dates if re.search(r'-(2025|2026)\s',d+' ')]
        title=re.search(r'<title>(.*?)</title>',h,re.S)
        out[name]={"code":code,"chapter":title.group(1).strip() if title else "","recent_amendments":sorted(set(recent)),"all_dates_sample":sorted(set(dates))[:8]}
        print(name,"|",code,"|",out[name]["chapter"][:70],"| RECENT:",out[name]["recent_amendments"],flush=True)
    except Exception as e:
        print(name,"ERR",e,flush=True)
    time.sleep(1.5)
json.dump(out,open("_ecode_scan_out.json","w"),indent=1)
