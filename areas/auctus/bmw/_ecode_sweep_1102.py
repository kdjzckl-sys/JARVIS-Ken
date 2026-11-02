import re,json,time,html,os
import requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
codes=json.load(open('_gc_nj_codes.json'))
OUT='_ecode_sweep_1102_out.json'
CAP=250
SINCE='2026-09-01'
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
s=requests.Session(); s.headers.update(UA)
KEY=re.compile(r'certificat|occupanc|property maintenance|housing|rental|inspection|registration|landlord|tenant|lead|vacant|short.?term|resale|smoke|dwelling',re.I)
PRI="""Aberdeen Allenhurst Allentown Asbury Atlantic Highlands Avon Belmar Bradley Beach Brielle Colts Neck Deal Eatontown Englishtown Fair Haven Farmingdale Freehold Hazlet Highlands Holmdel Howell Interlaken Keansburg Keyport Lake Como Little Silver Long Branch Manalapan Manasquan Marlboro Matawan Middletown Millstone Monmouth Beach Neptune Ocean Township Oceanport Red Bank Roosevelt Rumson Sea Bright Sea Girt Shrewsbury Spring Lake Tinton Falls Union Beach Upper Freehold Wall West Long Branch
Barnegat Bay Head Beach Haven Beachwood Berkeley Brick Eagleswood Harvey Cedars Island Heights Jackson Lacey Lakehurst Lakewood Lavallette Little Egg Long Beach Manchester Mantoloking Ocean Gate Pine Beach Plumsted Point Pleasant Seaside Heights Seaside Park Ship Bottom South Toms River Stafford Surf City Tuckerton Toms River
Carteret Cranbury Dunellen East Brunswick Edison Helmetta Highland Park Jamesburg Metuchen Middlesex Milltown Monroe New Brunswick North Brunswick Old Bridge Perth Amboy Piscataway Plainsboro Sayreville South Amboy South Brunswick South Plainfield South River Spotswood Woodbridge
Bedminster Bernards Bernardsville Bound Brook Branchburg Bridgewater Far Hills Franklin Green Brook Hillsborough Manville Millstone Montgomery North Plainfield Peapack Raritan Rocky Hill Somerville South Bound Brook Warren Watchung
Berkeley Heights Clark Cranford Elizabeth Fanwood Garwood Hillside Kenilworth Linden Mountainside New Providence Plainfield Rahway Roselle Scotch Plains Springfield Summit Westfield Winfield
Boonton Butler Chatham Chester Denville Dover East Hanover Florham Park Hanover Harding Jefferson Kinnelon Lincoln Park Madison Mendham Mine Hill Montville Morris Morristown Mount Arlington Mount Olive Mountain Lakes Netcong Parsippany Pequannock Randolph Riverdale Rockaway Roxbury Victory Gardens Washington Wharton
Bloomingdale Clifton Haledon Hawthorne Little Falls North Haledon Passaic Paterson Pompton Lakes Prospect Park Ringwood Totowa Wanaque Wayne West Milford Woodland Park
Belleville Bloomfield Caldwell Cedar Grove East Orange Essex Fells Glen Ridge Irvington Livingston Maplewood Millburn Montclair Newark North Caldwell Nutley Orange Roseland South Orange Verona West Caldwell West Orange""".replace('\n',' ')
toks=set(PRI.split())
def pri(n):
    base=re.sub(r'^(Township|Borough|City|Town|Village) of ','',n)
    return 0 if any(w in toks for w in base.split()) else 1
names=sorted([n for n in codes if n not in res],key=lambda n:(pri(n),n))
print("todo",len(names),flush=True)
req=0; consec=0; stop=False
def fetch(c):
    global req
    req+=1
    return s.get("https://ecode360.com/%s/laws"%c,timeout=40)
for i,n in enumerate(names):
    if req>=CAP or stop: break
    c=codes[n]
    try:
        r=fetch(c)
        if r.status_code==429:
            consec+=1
            if consec>=3:
                res[n]={"code":c,"status":429,"hits":[],"n_rows":None}
                print("3 consecutive 429s, stopping",flush=True); break
            time.sleep(90)
            r=fetch(c)
            if r.status_code==429:
                consec+=1
                res[n]={"code":c,"status":429,"hits":[],"n_rows":None}
                if consec>=3:
                    print("3 consecutive 429s, stopping",flush=True); break
                continue
        if r.status_code==200: consec=0
        if r.status_code!=200:
            res[n]={"code":c,"status":r.status_code,"hits":[],"n_rows":None}
            continue
        t=re.sub(r'<script.*?</script>','',r.text,flags=re.S)
        t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
        m=re.search(r'no longer appear in this section\.(.*?)By using eCode360',t)
        body=m.group(1).strip() if m else ''
        rows=re.findall(r'((?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+)\s*pdf\s*(\d{4}-\d{2}-\d{2})\s*(.*?)(?=(?:Ord|Local Law|L\.L\.)[\w\.\s]*?No\.?\s*[\w\-\./]+\s*pdf|$)',body)
        hits=[{"ord":a.strip(),"adopted":b,"subject":cc.strip()[:130]} for a,b,cc in rows if b>=SINCE and KEY.search(cc)]
        res[n]={"code":c,"status":r.status_code,"hits":hits,"n_rows":len(rows)}
        if hits:
            print("##",n,c,flush=True)
            for h in hits: print("   ",h["adopted"],h["ord"],"|",h["subject"],flush=True)
    except Exception as e:
        res[n]={"code":c,"err":str(e)}
    if i%25==0:
        json.dump(res,open(OUT,'w'),indent=0); print("  ...%d req=%d"%(i,req),flush=True)
    time.sleep(1.2)
json.dump(res,open(OUT,'w'),indent=0)
st={}
for v in res.values(): st[str(v.get('status',v.get('err')))]=st.get(str(v.get('status',v.get('err'))),0)+1
print("DONE requests",req,"muni",len(res),"status",st,"hits",sum(len(v.get('hits',[])) for v in res.values()),flush=True)
