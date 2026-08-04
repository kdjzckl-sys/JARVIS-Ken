import concurrent.futures as cf, hashlib, os, urllib.request, sys
os.makedirs('pages',exist_ok=True)
urls=[l.strip() for l in open('urls.txt') if l.strip()]
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'}
def go(u):
    n=hashlib.md5(u.encode()).hexdigest()[:12]
    p='pages/%s.html'%n
    if os.path.exists(p) and os.path.getsize(p)>1000: return
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
        open(p,'wb').write(d)
    except Exception as e:
        pass
with cf.ThreadPoolExecutor(16) as ex: list(ex.map(go,urls))
print(len(os.listdir('pages')))
