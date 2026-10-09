import csv,json,glob,re,os,sys
csv.field_size_limit(10**9)
root=r"C:\Users\lionelke\Downloads\JARVIS"
SUF1=r"\b(llc|l\s?l\s?c|inc|incorporated|corp|corporation|co|company|lp|l\s?p|llp|ltd|management|mgmt|advisors|advisor|advisers|adviser|group|holdings|us|usa|the|and|of)\b"
def norm(s,strip_cp=False):
    s=s.lower().replace("&"," and "); s=re.sub(r"\(.*?\)","",s); s=re.sub(r"[^a-z0-9 ]"," ",s)
    s=re.sub(SUF1," ",s)
    if strip_cp: s=re.sub(r"\b(capital|partners|partner|equity|investors|investment|investments|fund|funds)\b"," ",s)
    return re.sub(r"\s+"," ",s).strip()
names=set()
for f in glob.glob(os.path.join(root,"JARVIS/wiki/raw/agents/bmw/*.csv")):
    with open(f,encoding="utf-8-sig",errors="ignore") as fh:
        for r in csv.DictReader(fh):
            c=(r.get("company") or "").strip()
            if c: names.add(c)
d=json.load(open(os.path.join(root,"areas/auctus/lambo/deals.json"),encoding="utf-8-sig"))
deals=d if isinstance(d,list) else d.get("deals",list(d.values()))
for x in deals:
    if isinstance(x,dict):
        c=(x.get("company") or x.get("title") or x.get("name") or "").strip()
        if c: names.add(c)
ex={n.lower() for n in names}; st1={norm(n) for n in names}; st2={norm(n,True) for n in names}
st2.discard("")
EXC="mill point,madison river,sagewind,centre partners,coalesce,everside,grant avenue,achieve partners,avance,greylion,regal healthcare,long ridge,zmc,stella point,staple street,lincolnshire,orangewood,seaport capital,aterian,further global,assured healthcare,tzp,recognize partners,new 2nd,freedom 3,one madison,everview,grafine,jz partners,transcend,nms capital,castle harlan,halle capital,dunes point,new state capital,kain capital".split(",")
def num(s):
    s=(s or "").replace(",","").strip()
    try: return float(s)
    except: return None
F=os.path.expandvars(r"%TEMP%\bmw1008\x\IA_SEC_-_FIRM_ROSTER_FOIA_DOWNLOAD_-_34655879.CSV")
out=[];stats=dict(total=0,nynj=0,emp=0,pe=0,nohf=0,aum=0,MZ=0,exact=0,stem=0,excl=0)
for r in csv.DictReader(open(F,encoding="latin-1")):
    stats['total']+=1
    if r["Main Office State"] not in("NY","NJ"):continue
    stats['nynj']+=1
    e=num(r["5A"])
    if e is None or not(10<=e<=80):continue
    stats['emp']+=1
    if r["Any PE Funds"]!="Y":continue
    stats['pe']+=1
    if r["Any Hedge Funds"]=="Y":continue
    stats['nohf']+=1
    a=num(r["Total Gross Assets of Private Funds"])
    if a is None or not(150e6<=a<=3e9):continue
    stats['aum']+=1
    nm=r["Primary Business Name"].strip(); lg=r["Legal Name"].strip()
    if not re.match(r"[M-Zm-z]",nm):continue
    stats['MZ']+=1
    flag=""
    if nm.lower() in ex or lg.lower() in ex: stats['exact']+=1;continue
    if norm(nm) in st1 or norm(lg) in st1: stats['stem']+=1;continue
    if any(x in nm.lower() or x in lg.lower() for x in EXC): stats['excl']+=1;continue
    if norm(nm,True) in st2 or norm(lg,True) in st2: flag="CP-STRIPPED-HIT"
    out.append([nm,lg,r["Main Office City"],r["Main Office State"],r["Main Office Street Address 1"],r["Main Office Telephone Number"],str(int(e)),str(int(a)),r["Count of Private Funds - 7B(1)"],r["Organization CRD#"],flag])
out.sort(key=lambda x:x[0].lower())
with open(os.path.join(root,"runtime/bmw-r1/C-candidates.tsv"),"w",encoding="utf-8",newline="") as f:
    w=csv.writer(f,delimiter="\t");w.writerow("name legal city state street phone emp gross_assets n_funds crd flag".split());w.writerows(out)
print(stats,len(out))
for o in out: print(o[0],"|",o[2],o[3],o[6],int(o[7])//10**6,o[10])
