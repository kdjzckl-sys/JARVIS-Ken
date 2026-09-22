import json,os,re,collections,datetime
D=os.path.dirname(os.path.abspath(__file__))
contacts=json.load(open(os.path.join(D,"contacts.json")))
bldgs=json.load(open(os.path.join(D,"bldgs.json")))
# building index by registrationid
breg=collections.defaultdict(list)
for b in bldgs: breg[b["registrationid"]].append(b)
print("regids w/ bldgs",len(breg))
CUT_STALE=datetime.date(2025,9,1); CUT_CUR=datetime.date(2026,9,1)
def d(s):
    try: return datetime.date(*map(int,s[:10].split("-")))
    except: return None
agents=[c for c in contacts if c.get("type")=="Agent"]
print("agent rows",len(agents))
def norm(n):
    n=(n or "").upper().strip()
    n=re.sub(r'[^A-Z0-9& ]',' ',n); n=re.sub(r'\s+',' ',n).strip()
    n=re.sub(r'\b(LLC|L L C|INC|CORP|CORPORATION|CO|COMPANY|LTD|LP|LLP|L P)\b','',n)
    return re.sub(r'\s+',' ',n).strip()
firms=collections.defaultdict(lambda:{"names":collections.Counter(),"people":collections.Counter(),
  "addr":collections.Counter(),"regids":set(),"bldgs":{},"titles":collections.Counter()})
for c in agents:
    cn=c.get("corporationname")
    if not cn: continue
    k=norm(cn)
    if not k or len(k)<3: continue
    f=firms[k]; f["names"][cn.strip()]+=1
    fn=(c.get("firstname") or "").strip(); ln=(c.get("lastname") or "").strip()
    if fn or ln: f["people"][(fn+" "+ln).strip()]+=1
    if c.get("title"): f["titles"][c["title"].strip()]+=1
    a=" ".join(x for x in [c.get("businesshousenumber"),c.get("businessstreetname"),c.get("businessapartment")] if x)
    a2=", ".join(x for x in [a.strip(),c.get("businesscity"),c.get("businessstate"),c.get("businesszip")] if x)
    if a2.strip(): f["addr"][a2]+=1
    rid=c["registrationid"]; f["regids"].add(rid)
    for b in breg.get(rid,[]): f["bldgs"][b["buildingid"]]=b
rows=[]
for k,f in firms.items():
    n=len(f["bldgs"])
    if not (10<=n<=99): continue
    cur=stale=exp26=0
    for b in f["bldgs"].values():
        e=d(b.get("registrationenddate") or "")
        if not e: continue
        if e>CUT_CUR: cur+=1
        elif e<CUT_STALE: stale+=1
        else: exp26+=1
    if cur<1: continue   # must be currently filing
    rows.append({"key":k,"name":f["names"].most_common(1)[0][0],"bldgs":n,"current":cur,
      "lapsed_1yr":stale,"expired_2026cycle":exp26,
      "contact":f["people"].most_common(1)[0][0] if f["people"] else "",
      "people":[p for p,_ in f["people"].most_common(4)],
      "title":f["titles"].most_common(1)[0][0] if f["titles"] else "",
      "addr":f["addr"].most_common(1)[0][0] if f["addr"] else "",
      "boros":dict(collections.Counter(b["boro"] for b in f["bldgs"].values())),
      "samples":[{"a":f"{b.get('housenumber','')} {b.get('streetname','')}","boro":b.get("boro"),"zip":b.get("zip"),
                  "end":(b.get("registrationenddate") or "")[:10],"bin":b.get("bin")} for b in
                 sorted(f["bldgs"].values(),key=lambda x:(x.get("registrationenddate") or "9"))[:8]]})
print("in-band firms (10-99 bldgs, >=1 current):",len(rows))
# exclude servicers / gov / enterprise
BAD=["SHELLPOINT","FAY SERVICING","SELENE","MR COOPER","NATIONSTAR","OCWEN","PHH","SPS","SPECIALIZED LOAN",
 "CARRINGTON","RUSHMORE","BSI FINANCIAL","CENLAR","LOANCARE","FREEDOM MORTGAGE","PENNYMAC","NEWREZ",
 "WELLS FARGO","DEUTSCHE","US BANK","BANK OF NEW YORK","CITIBANK","JPMORGAN","HSBC","MTGLQ","WILMINGTON",
 "NYCHA","HOUSING AUTHORITY","CITY OF NEW YORK","DEPARTMENT OF","HPD","NEW YORK CITY","HOUSING PRESERVATION",
 "RELATED MANAGEMENT","GREYSTAR","FIRSTSERVICE","FIRST SERVICE","DOUGLAS ELLIMAN","COMPASS","CUSHMAN",
 "JLL","CBRE","BROOKFIELD","BLACKSTONE","AVALON","EQUITY RESIDENTIAL","TISHMAN","RUDIN","DURST","RELATED",
 "SETTLEMENT HOUSING","HOUSING PARTNERSHIP","PHIPPS","CATHOLIC CHARITIES","VOLUNTEERS OF AMERICA",
 "URBAN PATHWAYS","BREAKING GROUND","ACACIA","COMUNILIFE","SERVICES FOR THE UNDERSERVED"]
rows=[r for r in rows if not any(b in r["key"] for b in BAD)]
print("after servicer/gov/enterprise exclusion:",len(rows))
# dedupe vs deals.json
deals=json.load(open("/c/Users/lionelke/Downloads/JARVIS/areas/auctus/lambo/deals.json".replace("/c/","C:/",1)))
if isinstance(deals,dict): deals=deals.get("deals") or deals.get("rows") or list(deals.values())
dn=set()
for x in deals:
    if isinstance(x,dict):
        for fld in ("company","name","company_name","account"):
            if x.get(fld): dn.add(norm(str(x[fld])))
print("deals names",len(dn))
before=len(rows)
rows=[r for r in rows if r["key"] not in dn]
print("dupes vs pipeline removed:",before-len(rows),"| remaining",len(rows))
rows.sort(key=lambda r:(-r["lapsed_1yr"],-r["bldgs"]))
json.dump(rows,open(os.path.join(D,"inband.json"),"w"),indent=1)
for r in rows[:60]:
    print(f"{r['lapsed_1yr']:>3} lapsed | {r['bldgs']:>3} bldg | {r['current']:>3} cur | {r['name'][:44]:<44} | {r['contact'][:24]:<24} | {r['addr'][:46]}")
