import json,os,re,io,csv,glob,collections,datetime
D=os.path.dirname(os.path.abspath(__file__))
contacts=json.load(open(os.path.join(D,"contacts.json")))
bldgs=json.load(open(os.path.join(D,"bldgs.json")))
breg=collections.defaultdict(list)
for b in bldgs: breg[b["registrationid"]].append(b)
CUT_STALE=datetime.date(2025,9,1); CUT_CUR=datetime.date(2026,9,1)
def d(s):
    try: return datetime.date(*map(int,s[:10].split("-")))
    except: return None
SUF=r'\b(LLC|LLP|INC|CORP|CORPORATION|CO|COMPANY|LTD|LP|GROUP|THE)\b'
def norm(n):
    n=(n or "").upper()
    n=n.replace("&"," AND ")
    n=re.sub(r'[^A-Z0-9 ]',' ',n); n=re.sub(r'\s+',' ',n).strip()
    n=re.sub(SUF,'',n)
    return re.sub(r'[^A-Z0-9]','',n)
JUNK={"NOTAPPLICABLE","SELF","SELFMANAGED","OWNER","NA","NONE","SAME","SELFMANAGING","MANAGEMENT",
 "REALESTATE","PROPERTYMANAGEMENT","SAMEASABOVE","N","OWNERMANAGED","SELFMANAGE","PRIVATE","INDIVIDUAL"}
agents=[c for c in contacts if c.get("type")=="Agent"]
firms=collections.defaultdict(lambda:{"names":collections.Counter(),"people":collections.Counter(),
  "addr":collections.Counter(),"bldgs":{},"titles":collections.Counter(),"zips":collections.Counter()})
for c in agents:
    cn=c.get("corporationname")
    if not cn: continue
    k=norm(cn)
    if not k or len(k)<4 or k in JUNK: continue
    f=firms[k]; f["names"][cn.strip()]+=1
    fn=(c.get("firstname") or "").strip().title(); ln=(c.get("lastname") or "").strip().title()
    if fn or ln: f["people"][(fn+" "+ln).strip()]+=1
    if c.get("title"): f["titles"][c["title"].strip()]+=1
    a=" ".join(x for x in [c.get("businesshousenumber"),c.get("businessstreetname"),c.get("businessapartment")] if x)
    a2=", ".join(x for x in [a.strip(),(c.get("businesscity") or "").title(),c.get("businessstate"),c.get("businesszip")] if x)
    if a2.strip(): f["addr"][a2]+=1
    if c.get("businesszip"): f["zips"][c["businesszip"][:5]]+=1
    for b in breg.get(c["registrationid"],[]): f["bldgs"][b["buildingid"]]=b
rows=[]
for k,f in firms.items():
    n=len(f["bldgs"])
    if not (10<=n<=99): continue
    cur=stale=exp26=0; worst=None
    for b in f["bldgs"].values():
        e=d(b.get("registrationenddate") or "")
        if not e: continue
        if e>CUT_CUR: cur+=1
        elif e<CUT_STALE:
            stale+=1
            if worst is None or e<worst: worst=e
        else: exp26+=1
    if cur<1: continue
    rows.append({"key":k,"name":f["names"].most_common(1)[0][0],"bldgs":n,"current":cur,
      "lapsed_1yr":stale,"expired_2026cycle":exp26,"oldest_lapse":worst.isoformat() if worst else "",
      "contact":f["people"].most_common(1)[0][0] if f["people"] else "",
      "people":[p for p,_ in f["people"].most_common(5)],
      "title":f["titles"].most_common(1)[0][0] if f["titles"] else "",
      "addr":f["addr"].most_common(1)[0][0] if f["addr"] else "",
      "zip":f["zips"].most_common(1)[0][0] if f["zips"] else "",
      "boros":dict(collections.Counter(b["boro"] for b in f["bldgs"].values())),
      "lapsed_samples":[{"a":f"{b.get('housenumber','')} {b.get('streetname','')}".strip(),"boro":b.get("boro"),
          "zip":b.get("zip"),"end":(b.get("registrationenddate") or "")[:10],"bin":b.get("bin")}
          for b in sorted([x for x in f["bldgs"].values() if d(x.get("registrationenddate") or "") and d(x["registrationenddate"])<CUT_STALE],
                          key=lambda x:x["registrationenddate"])[:6]]})
print("A in-band (10-99 bldg, >=1 current filing):",len(rows))
BAD=["SHELLPOINT","FAYSERVIC","SELENE","MRCOOPER","NATIONSTAR","OCWEN","PHH","SPECIALIZEDLOAN","CARRINGTON",
 "RUSHMORE","BSIFINANCIAL","CENLAR","LOANCARE","FREEDOMMORTGAGE","PENNYMAC","NEWREZ","WELLSFARGO","DEUTSCHE",
 "USBANK","BANKOFNEWYORK","CITIBANK","JPMORGAN","HSBC","MTGLQ","WILMINGTON","SERVICING","MORTGAGE",
 "NYCHA","HOUSINGAUTHORITY","CITYOFNEWYORK","DEPARTMENTOF","HOUSINGPRESERVATION","NEWYORKCITYHOUSING",
 "RELATEDMANAGEMENT","GREYSTAR","FIRSTSERVICE","DOUGLASELLIMAN","CUSHMAN","CBRE","BROOKFIELD","BLACKSTONE",
 "AVALON","EQUITYRESIDENTIAL","TISHMAN","RUDIN","DURSTORG","WINNRESIDENTIAL","WINNCOMPANIES","PENNROSE",
 "SETTLEMENTHOUSING","HOUSINGPARTNERSHIP","PHIPPS","CATHOLICCHARITIES","VOLUNTEERSOFAMERICA","URBANPATHWAYS",
 "BREAKINGGROUND","ACACIANETWORK","COMUNILIFE","SERVICESFORTHEUNDERSERVED","HOUSINGWORKS","CAMBA","BRC",
 "WESTHARLEMGROUP","BRONXPRO","NONPROFIT","HDFC","MUTUALHOUSING","SUSHOUSING","ODAPRIMARY"]
rows=[r for r in rows if not any(b in r["key"] for b in BAD)]
print("B after servicer/gov/nonprofit/enterprise exclusion:",len(rows))
deals=json.load(io.open(r"C:\Users\lionelke\Downloads\JARVIS\areas\auctus\lambo\deals.json",encoding="utf-8-sig",errors="replace"))
if isinstance(deals,dict): deals=deals.get("deals") or deals.get("rows") or list(deals.values())
dn=set()
for x in deals:
    if isinstance(x,dict):
        for fld in ("company","name","company_name","account"):
            if x.get(fld): dn.add(norm(str(x[fld])))
pri=0
for fp in glob.glob(r"C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\bmw\*.csv"):
    for r in csv.DictReader(io.open(fp,encoding="utf-8-sig",errors="replace")):
        if r.get("company"): dn.add(norm(r["company"])); pri+=1
print("dedupe keys: deals",len(deals),"| prior csv rows",pri,"| total",len(dn))
before=len(rows); rows=[r for r in rows if r["key"] not in dn]
print("C dupes vs pipeline+prior CSVs removed:",before-len(rows),"| NET-NEW:",len(rows))
rows.sort(key=lambda r:(-r["lapsed_1yr"],-r["bldgs"]))
json.dump(rows,open(os.path.join(D,"inband.json"),"w"),indent=1)
print()
for i,r in enumerate(rows[:55]):
    print(f"{i:>2}|{r['lapsed_1yr']:>3}L {r['bldgs']:>3}B {r['current']:>3}C| {r['name'][:40]:<40}| {r['contact'][:21]:<21}| {r['title'][:12]:<12}| {r['addr'][:40]}")
