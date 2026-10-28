import sys, re, json, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
for h in sys.argv[1:]:
    try:
        req=urllib.request.Request(f"https://www.tiktok.com/@{h}",headers={'User-Agent':UA,'Accept-Language':'en-US'})
        html=urllib.request.urlopen(req,timeout=25).read().decode('utf-8','replace')
        m=re.search(r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>',html,re.S)
        if not m: print(h,'NO_SSR',len(html)); continue
        d=json.loads(m.group(1))
        ud=d.get('__DEFAULT_SCOPE__',{}).get('webapp.user-detail',{})
        u=ud.get('userInfo',{}); us=u.get('user',{}); st=u.get('stats',{})
        print(json.dumps({'h':h,'code':ud.get('statusCode'),'nick':us.get('nickname'),'sig':(us.get('signature') or '')[:140],'link':(us.get('bioLink') or {}).get('link'),'verified':us.get('verified'),'fol':st.get('followerCount'),'hearts':st.get('heartCount'),'videos':st.get('videoCount')},ensure_ascii=False))
    except Exception as e:
        print(h,'ERR',str(e)[:80])
