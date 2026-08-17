import re,json,time,sys,html
import requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
codes=json.load(open("_ecode_scan_out.json"))
s=requests.Session(); s.headers.update(UA)
res={}
for name,d in codes.items():
    c=d.get("code")
    if not c: continue
    try:
        r=s.get("https://ecode360.com/%s/laws"%c,timeout=45)
        t=re.sub(r'<script.*?</script>','',r.text,flags=re.S)
        t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
        m=re.search(r'no longer appear in this section\.(.*?)By using eCode360',t)
        body=m.group(1).strip() if m else t[:0]
        rows=re.findall(r'(Ord(?:inance)?\.?\s*No\.?\s*[\w\-\./]+)\s*pdf\s*(\d{4}-\d{2}-\d{2})\s*(.*?)(?=Ord|$)',body)
        res[name]={"code":c,"rows":[{"ord":a.strip(),"adopted":b,"subject":cc.strip()[:90]} for a,b,cc in rows]}
        print("==",name,c)
        for a,b,cc in rows: print("   ",b,a,"|",cc.strip()[:80])
        if not rows: print("    (none / parse-miss) raw:",body[:200])
    except Exception as e:
        print(name,"ERR",e)
    time.sleep(1.5)
json.dump(res,open("_ecode_laws_out.json","w"),indent=1)
