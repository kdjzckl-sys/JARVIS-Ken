import json,re,sys
D=json.load(open('runtime/_bmw_dedupe_0907.json'))
EX=set(D['exact']); ST=set(D['stems'])
def norm(s):
    s=(s or "").lower().strip()
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    toks=[t for t in s.split() if t not in {
      'llc','inc','corp','co','company','the','group','realty','real','estate',
      'properties','property','management','mgmt','partners','associates','assoc',
      'brokerage','agency','team','holdings','ltd','lp','pllc','pc','and','of','services','service','realtors'}]
    return " ".join(toks)
for line in sys.argv[1:]:
    n=norm(line)
    flags=[]
    if line.lower() in EX: flags.append("EXACT-DUP")
    if n and n in ST: flags.append("STEM-DUP(%s)"%n)
    print(("DUP  " if flags else "NEW  ")+line+("  <- "+", ".join(flags) if flags else "   [stem: %s]"%n))
