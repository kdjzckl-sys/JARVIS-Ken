import json,urllib.request,ssl,re,sys
b=json.load(open('bin/career/boards.json',encoding='utf-8'))
ctx=ssl.create_default_context()
out={}
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'})
    return urllib.request.urlopen(r,timeout=30,context=ctx).read().decode('utf-8','replace')
rows=[]
for tok,name in b['greenhouse'].items():
    try:
        d=json.loads(get(f'https://boards-api.greenhouse.io/v1/boards/{tok}/jobs'))
        js=d.get('jobs',[])
        for j in js: rows.append((name,j.get('title',''),j.get('absolute_url',''),(j.get('location') or {}).get('name','')))
        print(f'OK   {name:35} {len(js)}')
    except Exception as e: print(f'FAIL {name:35} {e}')
for tok,name in b['ashby'].items():
    try:
        d=json.loads(get(f'https://api.ashbyhq.com/posting-api/job-board/{tok}'))
        js=d.get('jobs',[])
        for j in js: rows.append((name,j.get('title',''),j.get('jobUrl',''),j.get('location','')))
        print(f'OK   {name:35} {len(js)}')
    except Exception as e: print(f'FAIL {name:35} {e}')
json.dump(rows,open('.tmp-hunter/allrows.json','w',encoding='utf-8'))
print('TOTAL POSTINGS',len(rows))
KW=re.compile(r'intern|student|campus|university|new grad|graduate program|analyst program|ambassador|fellow|apprentice|early career|summer 20|sophomore|residen',re.I)
hits=[r for r in rows if KW.search(r[1])]
print('STUDENT-RELEVANT',len(hits))
for r in hits: print(' |'.join(r))
