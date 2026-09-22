import json,os,re,collections
D=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(os.path.join(D,"inband.json")))
def addrkey(a):
    a=(a or "").upper(); m=re.match(r'\s*([0-9\-]+)\s+([A-Z0-9 ]+?)(?:\s+(?:STE|SUITE|FL|FLOOR|APT|OFC|OFFICE|RM|#|\d+[A-Z]?\b).*)?,',a)
    z=re.search(r'(\d{5})\s*$',a)
    if not m: return None
    return (m.group(1),re.sub(r'\s+',' ',m.group(2)).strip()[:14],z.group(1) if z else "")
# merge same firm: same address key AND first 4 chars of name key match
groups=collections.defaultdict(list)
for r in rows:
    ak=addrkey(r["addr"]); groups[(ak,r["key"][:5]) if ak else ("X",r["key"])].append(r)
merged=[]
for g,rs in groups.items():
    if len(rs)==1: merged.append(rs[0]); continue
    base=max(rs,key=lambda x:x["bldgs"]); 
    m=dict(base)
    m["bldgs"]=sum(x["bldgs"] for x in rs); m["current"]=sum(x["current"] for x in rs)
    m["lapsed_1yr"]=sum(x["lapsed_1yr"] for x in rs); m["expired_2026cycle"]=sum(x["expired_2026cycle"] for x in rs)
    ppl=[];ls=[]
    for x in rs:
        ppl+= x["people"]; ls+=x["lapsed_samples"]
    m["people"]=list(dict.fromkeys(ppl))[:8]
    m["lapsed_samples"]=sorted({(s["a"],s["boro"],s["zip"],s["end"],s["bin"]):s for s in ls}.values(),key=lambda s:s["end"])[:6]
    m["aliases"]=[x["name"] for x in rs]
    m["merged"]=len(rs)
    merged.append(m)
print("after same-firm merge:",len(merged),"(was",len(rows),")")
for m in merged:
    if m.get("merged"): print("  MERGED:",m["aliases"])
merged=[m for m in merged if 10<=m["bldgs"]<=120]
# DOS join
dos=json.load(open(os.path.join(D,"dos.json")))
def nb(s):
    s=(s or "").upper(); s=s.replace("&"," AND "); s=re.sub(r'[^A-Z0-9 ]',' ',s)
    s=re.sub(r'\b(LLC|LLP|INC|CORP|CORPORATION|CO|COMPANY|LTD|LP|GROUP|THE)\b','',s)
    return re.sub(r'[^A-Z0-9]','',s)
didx=collections.defaultdict(list)
for x in dos: 
    k=nb(x.get("business_name"))
    if k: didx[k].append(x)
def person(n):
    p=(n or "").split()
    return " ".join(p[:3]).title()
hit=0
for m in merged:
    cands=didx.get(m["key"],[])
    if not cands and len(m["key"])>7:
        for k2 in didx:
            if k2.startswith(m["key"][:12]) and abs(len(k2)-len(m["key"]))<6: cands=didx[k2]; break
    cb=[c for c in cands if c.get("license_type")=="CORPORATE BROKER"]
    m["dos_corp_broker"]=person(cb[0]["license_holder_name"]) if cb else ""
    m["dos_license"]=cb[0]["license_number"] if cb else ""
    m["dos_exp"]=(cb[0].get("license_expiration_date") or "")[:10] if cb else ""
    m["dos_assoc"]=[person(c.get("license_holder_name")) for c in cands if c.get("license_type")!="CORPORATE BROKER"][:4]
    m["dos_addr"]=(cb[0].get("business_address_1","")+", "+cb[0].get("business_city","")) if cb else ""
    if cb: hit+=1
print("DOS corporate-broker resolved:",hit,"/",len(merged))
merged.sort(key=lambda r:(-r["lapsed_1yr"],-r["bldgs"]))
json.dump(merged,open(os.path.join(D,"cands.json"),"w"),indent=1)
for i,r in enumerate(merged[:60]):
    print(f"{i:>2}|{r['lapsed_1yr']:>3}L {r['bldgs']:>3}B {r['current']:>3}C|{r['name'][:36]:<36}|{r['contact'][:19]:<19}|DOS:{r['dos_corp_broker'][:20]:<20}|{r['addr'][:34]}")
