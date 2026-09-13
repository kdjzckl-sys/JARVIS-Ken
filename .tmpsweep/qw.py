import json,sys,re
d=json.load(open(sys.argv[1],encoding='utf-8'))
try:
    ml=d['data']['result']['items']['mainline']
except Exception:
    print('no items'); sys.exit()
for blk in ml:
    for it in blk.get('items',[]):
        if not isinstance(it,dict): continue
        u=it.get('url'); t=re.sub('<[^>]+>','',it.get('title','') or '')
        if u: print(t[:75],'||',u[:120])
