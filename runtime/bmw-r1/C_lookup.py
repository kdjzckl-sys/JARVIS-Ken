import csv,sys,os
csv.field_size_limit(10**9)
F=os.path.expandvars(r"%TEMP%\bmw1008\x\IA_SEC_-_FIRM_ROSTER_FOIA_DOWNLOAD_-_34655879.CSV")
pats=[p.lower() for p in sys.argv[1:]]
for r in csv.DictReader(open(F,encoding="latin-1")):
    n=(r["Primary Business Name"]+" "+r["Legal Name"]).lower()
    if any(p in n for p in pats):
        print(r["Primary Business Name"],"|",r["Legal Name"],"|",r["Main Office Street Address 1"],r["Main Office City"],r["Main Office State"],r["Main Office Telephone Number"],"| emp",r["5A"],"| PE",r["Any PE Funds"],"HF",r["Any Hedge Funds"],"| gross",r["Total Gross Assets of Private Funds"],"| CRD",r["Organization CRD#"])
