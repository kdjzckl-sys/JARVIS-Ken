import re,json,sys,time,subprocess,tempfile,os
import requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
d=json.load(open('_ecode_sweep_1102_out.json'))
want=sys.argv[1:]
for n,v in d.items():
    if not v.get('hits') or not any(w in n for w in want): continue
    code=v['code']
    r=requests.get("https://ecode360.com/%s/laws"%code,headers=UA,timeout=40)
    for h in v['hits']:
        title=h['ord']
        m=re.search(r'href="(/%s/laws/(LF\d+)\.pdf)"[^>]*title="%s"'%(code,re.escape(title)),r.text)
        if not m: print(n,title,'no link');continue
        url="https://ecode360.com"+m.group(1)
        time.sleep(1.2)
        p=requests.get(url,headers=UA,timeout=60)
        fd,path=tempfile.mkstemp(suffix='.pdf'); os.write(fd,p.content); os.close(fd)
        txt=subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
        os.remove(path)
        txt=re.sub(r'\s+',' ',txt)
        print("=====",n,title,h['adopted'],url,len(txt))
        print(txt[:2200])
