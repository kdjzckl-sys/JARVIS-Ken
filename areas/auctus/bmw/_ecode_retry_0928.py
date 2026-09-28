import re,json,time,html,sys,requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
KEY=re.compile(r'certificat|occupanc|property maintenance|housing|rental|inspection|registration|landlord|tenant|lead|vacant|short.?term|resale|smoke|dwelling',re.I)
s=requests.Session(); s.headers.update(UA)
for OUT,since,ny in (('_ecode_sweep_0928_ny_out.json','2026-05-01',True),('_ecode_sweep_0928_out.json','2026-07-01',False)):
    res=json.load(open(OUT))
    todo=[n for n,v in res.items() if 'err' in v or v.get('n_rows',1)==0 or ('skip' in v and 'rror' in v['skip'])]
    print(OUT,'retry',len(todo),flush=True)
    for n in todo:
        c=res[n]['code']
        for att in range(5):
            try: r=s.get("https://ecode360.com/%s/laws"%c,timeout=40)
            except Exception as e: r=None
            if r is not None and r.status_code==429: time.sleep(20*(att+1)); continue
            break
        if r is None: continue
        ttl=re.search(r'<title>(.*?)</title>',r.text,re.S); ttl=ttl.group(1).strip() if ttl else ''
        if ny and ', NY' not in ttl and 'New York' not in ttl: res[n]={'code':c,'skip':ttl[:80],'status':r.status_code}; time.sleep(2); continue
        t=re.sub(r'<script.*?</script>','',r.text,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
        m=re.search(r'no longer appear in this section\.(.*?)By using eCode360',t); body=m.group(1).strip() if m else ''
        rows=re.findall(r'((?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+)\s*pdf\s*(\d{4}-\d{2}-\d{2})\s*(.*?)(?=(?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+\s*pdf|$)',body)
        hits=[{"ord":a.strip(),"adopted":b,"subject":cc.strip()[:130]} for a,b,cc in rows if b>=since and KEY.search(cc)]
        res[n]={"code":c,"hits":hits,"n_rows":len(rows),"status":r.status_code}
        if hits:
            print("##",n,c,flush=True)
            for h in hits: print("   ",h["adopted"],h["ord"],"|",h["subject"],flush=True)
        json.dump(res,open(OUT,'w'),indent=0)
        time.sleep(2)
    json.dump(res,open(OUT,'w'),indent=0)
print('DONE',flush=True)
