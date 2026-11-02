import re,sys,subprocess,tempfile,os,requests
UA={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
url=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else None; w=int(sys.argv[3]) if len(sys.argv)>3 else 6000
p=requests.get(url,headers=UA,timeout=60)
fd,path=tempfile.mkstemp(suffix='.pdf'); os.write(fd,p.content); os.close(fd)
txt=re.sub(r'\s+',' ',subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout)
os.remove(path)
print(len(txt))
if pat:
    for m in re.finditer(pat,txt,re.I):
        print('--',txt[max(0,m.start()-200):m.start()+500]);
else:
    print(txt[:w])
