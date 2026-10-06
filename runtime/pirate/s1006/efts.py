import json,urllib.request,sys,time,urllib.parse
UA={"User-Agent":"HallStreetFund-research admin@example.com"}
forms=sys.argv[1].split(',');start=sys.argv[2];q=sys.argv[3] if len(sys.argv)>3 else '"Seton Hall University"'
out=[]
for f in forms:
  for frm in range(0,500,100):
    u="https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode({"q":q,"forms":f,"startdt":start,"enddt":"2026-10-06","from":frm})
    try:d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
    except Exception as e: print(f,'ERR',e);break
    hs=d['hits']['hits']
    if frm==0: print(f,'total',d['hits']['total']['value'],flush=True)
    for h in hs:
      s=h['_source'];adsh,fn=h['_id'].split(':')
      out.append({"form":s.get('form'),"date":s.get('file_date'),"name":(s.get('display_names') or [''])[0],"cik":s['ciks'][0],"url":"https://www.sec.gov/Archives/edgar/data/%s/%s/%s"%(int(s['ciks'][0]),adsh.replace('-',''),fn)})
    if len(hs)<100:break
    time.sleep(0.3)
json.dump(out,open('efts_%s.json'%start,'w'),indent=0)
for o in out: print(o['form'],o['date'],o['name'][:70],o['url'])
