import json,urllib.request,re,html,sys,time,concurrent.futures as cf
import sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
UA={"User-Agent":"HallStreetFund-research admin@example.com"}
docs=json.load(open(sys.argv[1]));skip=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else None
seen=set();todo=[]
for d in docs:
  if d['url'] in seen or d['url'].endswith('.pdf'):continue
  if skip and skip.search(d['name']):continue
  seen.add(d['url']);todo.append(d)
def f(d):
  try:
    b=urllib.request.urlopen(urllib.request.Request(d['url'],headers=UA),timeout=60).read().decode('utf-8','ignore')
  except Exception as e: return d,[str(e)]
  t=re.sub(r'<[^>]+>',' ',b);t=re.sub(r'\s+',' ',html.unescape(t));tl=t.lower();out=[];i=tl.find('seton hall')
  while i>=0:
    out.append(t[max(0,i-900):i+200]);i=tl.find('seton hall',i+300)
  return d,out
res={}
with cf.ThreadPoolExecutor(4) as ex:
  for d,o in ex.map(f,todo):
    key=d['name'][:60]
    for c in o:
      sig=c[-400:]
      if sig in res.setdefault(key,{}):continue
      res[key][sig]=(d['form'],d['url'],c)
for k,v in res.items():
  for sig,(fm,u,c) in v.items():
    print("#####",k,"|",fm,"|",u);print(c);print()
