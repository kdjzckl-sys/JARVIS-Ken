import json,re,os,glob
rows=json.load(open('.tmp-hunter/allrows.json',encoding='utf-8'))
print('total postings',len(rows))
KW=re.compile(r'intern|student|campus|university|ambassador|fellow|apprentice|early career|sophomore|residency|new grad',re.I)
US=re.compile(r'new york|nyc|nj|new jersey|remote|united states|\bus\b|usa|chicago|boston|san francisco|austin|seattle|los angeles|miami|hoboken|jersey city|stamford|greenwich',re.I)
BAD=re.compile(r'london|amsterdam|paris|singapore|hong kong|shanghai|tokyo|japan|bristol|sydney|dublin|toronto|bangalore|india|mumbai|munich|berlin|zurich|seoul|taipei',re.I)
hits=[r for r in rows if KW.search(r[1]) and US.search(r[3] or '') and not BAD.search(r[3] or '')]
# existing board urls
have=set()
for p in glob.glob('areas/career/roles/*.md'):
    t=open(p,encoding='utf-8',errors='replace').read()
    for m in re.findall(r'https?://\S+',t): have.add(m.strip().rstrip('>),."\''))
def seen(u):
    jid=re.search(r'(\d{6,})',u)
    if jid and any(jid.group(1) in h for h in have): return True
    return u in have
new=[r for r in hits if not seen(r[2])]
print('student-relevant US:',len(hits),' | not already on board:',len(new))
with open('.tmp-hunter/new.txt','w',encoding='utf-8') as f:
    for r in sorted(new): f.write(' | '.join(r)+'\n')
print(open('.tmp-hunter/new.txt',encoding='utf-8').read()[:200])
