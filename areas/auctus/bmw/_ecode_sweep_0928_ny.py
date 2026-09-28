import re,json,time,html,os
import requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
codes=json.load(open('_gc_ny_target_codes.json'))
OUT='_ecode_sweep_0928_ny_out.json'
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
s=requests.Session(); s.headers.update(UA)
KEY=re.compile(r'certificat|occupanc|property maintenance|housing|rental|inspection|registration|landlord|tenant|lead|vacant|short.?term|resale|smoke|dwelling',re.I)
names=[n for n in codes if n not in res]
print("todo",len(names),flush=True)
for i,n in enumerate(names):
    c=codes[n]
    try:
        r=s.get("https://ecode360.com/%s/laws"%c,timeout=40)
        ttl=re.search(r'<title>(.*?)</title>',r.text,re.S); ttl=ttl.group(1).strip() if ttl else ''
        if ', NY' not in ttl and 'New York' not in ttl:
            res[n]={'code':c,'skip':ttl[:80]}; continue
        t=re.sub(r'<script.*?</script>','',r.text,flags=re.S)
        t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
        m=re.search(r'no longer appear in this section\.(.*?)By using eCode360',t)
        body=m.group(1).strip() if m else ''
        rows=re.findall(r'((?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+)\s*pdf\s*(\d{4}-\d{2}-\d{2})\s*(.*?)(?=(?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+\s*pdf|$)',body)
        hits=[{"ord":a.strip(),"adopted":b,"subject":cc.strip()[:130]} for a,b,cc in rows
              if b>='2026-05-01' and KEY.search(cc)]
        res[n]={"code":c,"hits":hits,"n_rows":len(rows)}
        if hits:
            print("##",n,c,flush=True)
            for h in hits: print("   ",h["adopted"],h["ord"],"|",h["subject"],flush=True)
    except Exception as e:
        res[n]={"code":c,"err":str(e)}
    if i%25==0:
        json.dump(res,open(OUT,'w'),indent=0); print("  ...%d/%d"%(i,len(names)),flush=True)
    time.sleep(0.5)
json.dump(res,open(OUT,'w'),indent=0)
print("DONE",len(res),flush=True)
