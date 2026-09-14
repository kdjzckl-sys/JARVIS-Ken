import json,urllib.request,re,html,sys
def gh(board,jid):
    u=f'https://boards-api.greenhouse.io/v1/boards/{board}/jobs/{jid}'
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8','replace'))
T=[('robinhood','8193710'),('robinhood','8193484'),('robinhood','8198223'),('robinhood','8198198'),
   ('drweng','7993004'),('drweng','7992670'),('drweng','7993195'),('brex','8308368002'),
   ('point72','8492784002'),('gardacp','6146213004')]
for b,j in T:
    try: d=gh(b,j)
    except Exception as e: print('###',b,j,'FAIL',e); continue
    t=html.unescape(re.sub('<[^>]+>',' ',d.get('content','')))
    t=' '.join(t.split())
    print('###',b,j,'|',d.get('title'),'|',(d.get('location') or {}).get('name'),'| updated',d.get('updated_at'),'| url',d.get('absolute_url'))
    pats=r'(?:graduat\w*|class of|sophomore|junior|senior|rising|deadline|apply by|eligib\w*|enrolled|degree program|\$\d{2,3},\d{3}|hourly|per hour|pursuing)'
    seen=set()
    for m in re.findall(r'[^.]{0,150}'+pats+r'[^.]{0,200}\.',t,re.I)[:8]:
        s=m.strip()[:300]
        if s not in seen: seen.add(s); print('   >',s)
    print()
