import sys,re,html,subprocess
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0 Safari/537.36"
def get(url):
    r=subprocess.run(['curl','-s','-L','-m','40','-A',UA,'-w','\n<<HTTP:%{http_code} URL:%{url_effective}>>',url],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return r.stdout
def totext(h):
    h=re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>','',h)
    h=re.sub(r'(?i)<br\s*/?>|</p>|</div>|</li>|</h\d>|</tr>','\n',h)
    t=re.sub(r'<[^>]+>',' ',h); t=html.unescape(t)
    lines=[' '.join(l.split()) for l in t.split('\n')]
    return '\n'.join(l for l in lines if l)
if __name__=='__main__':
    url=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else None; maxl=int(sys.argv[3]) if len(sys.argv)>3 else 80
    raw=get(url); m=re.search(r'<<HTTP:(\d+) URL:(.*?)>>',raw); print('###',url,'->',m.group(1) if m else '?', m.group(2) if m else '')
    t=totext(raw)
    if pat:
        rx=re.compile(pat,re.I); n=0
        for l in t.split('\n'):
            if rx.search(l): print('  ',l[:220]); n+=1
            if n>=maxl: break
    else: print(t[:6000])
