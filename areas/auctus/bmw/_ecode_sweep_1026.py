import re,json,time,html,os
import requests
# 2026-10-26: 1019 sweep, NEW flag vs 0928+1019 passes.
D='C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw/'
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
codes=json.load(open(D+'_gc_nj_codes.json'))
OUT=D+'_ecode_sweep_1026_out.json'
prev={**json.load(open(D+'_ecode_sweep_0928_out.json'))}; prev2=json.load(open(D+'_ecode_sweep_1019_out.json'))
seen={(n,h['ord']) for P in (prev,prev2) for n,v in P.items() for h in v.get('hits',[])}
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
s=requests.Session(); s.headers.update(UA)
KEY=re.compile(r'certificat|occupanc|property maintenance|housing|rental|inspection|registration|landlord|tenant|lead|vacant|short.?term|resale|smoke|dwelling',re.I)
SINCE='2026-08-15'
names=[n for n in codes if n not in res or res[n].get('status')!=200]
print("todo",len(names),flush=True)
for i,n in enumerate(names):
    c=codes[n]; r=None
    for att in range(5):
        try: r=s.get("https://ecode360.com/%s/laws"%c,timeout=40)
        except Exception as e: r=None; time.sleep(5); continue
        if r.status_code==429: time.sleep(20*(att+1)); continue
        break
    if r is None: res[n]={"code":c,"err":"no response","status":0}; continue
    if r.status_code!=200: res[n]={"code":c,"status":r.status_code}; continue
    t=re.sub(r'<script.*?</script>','',r.text,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    m=re.search(r'no longer appear in this section\.(.*?)By using eCode360',t)
    body=m.group(1).strip() if m else ''
    rows=re.findall(r'((?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+)\s*pdf\s*(\d{4}-\d{2}-\d{2})\s*(.*?)(?=(?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+\s*pdf|$)',body)
    hits=[{"ord":a.strip(),"adopted":b,"subject":cc.strip()[:130],"new":(n,a.strip()) not in seen} for a,b,cc in rows
          if b>=SINCE and KEY.search(cc)]
    res[n]={"code":c,"hits":hits,"n_rows":len(rows),"status":200}
    for h in hits:
        if h["new"]: print("## NEW",n,c,h["adopted"],h["ord"],"|",h["subject"],flush=True)
    if i%25==0:
        json.dump(res,open(OUT,'w'),indent=0); print("  ...%d/%d"%(i,len(names)),flush=True)
    time.sleep(1.0)
json.dump(res,open(OUT,'w'),indent=0)
bad=[n for n,v in res.items() if v.get('status')!=200]
print("DONE",len(res),"non-200:",len(bad),flush=True)
