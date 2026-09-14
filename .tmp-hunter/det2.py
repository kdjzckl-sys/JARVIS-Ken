import json,urllib.request,re,html
def gh(board,jid):
    u=f'https://boards-api.greenhouse.io/v1/boards/{board}/jobs/{jid}'
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return json.loads(urllib.request.urlopen(r,timeout=30).read().decode('utf-8','replace'))
for b,j in [('robinhood','8193710'),('robinhood','8193484'),('drweng','7993004'),('drweng','7992670'),('gardacp','6146213004')]:
    d=gh(b,j); t=' '.join(html.unescape(re.sub('<[^>]+>',' ',d.get('content',''))).split())
    open(f'.tmp-hunter/{b}-{j}.txt','w',encoding='utf-8').write(t)
    print('###',b,j,d.get('title'))
    i=t.lower().find('what you bring')
    if i<0: i=t.lower().find('tell me if you have')
    if i<0: i=t.lower().find('qualification')
    if i<0: i=t.lower().find('you have')
    print(t[i:i+1100] if i>=0 else t[:1100])
    print()
