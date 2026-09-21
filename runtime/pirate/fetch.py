import re,html,subprocess,sys,json
urls={
 "harnischfeger":"https://www.pgim.com/fixed-income/biography/andrew-harnischfeger-cfa",
 "lithgow":"https://www.pgim.com/us/en/institutional/about/biographies/quantitative-solutions/edward-j-lithgow",
 "motta":"https://www.pgim.com/us/en/institutional/about/biographies/fixed-income/scott-motta-cfa-frm",
 "horbacz":"https://www.pgim.com/fixed-income/biography/gary-horbacz-cfa",
 "mak":"https://www.pgim.com/investments/biography/johnny-mak",
 "khalil":"https://www.stonex.com/en-us/business/prime-services/meet-the-team/joseph-khalil/",
}
for k,u in urls.items():
    subprocess.run(["curl","-sL","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64)","-o",k+".html",u])
    t=open(k+".html",encoding="utf-8",errors="ignore").read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    i=t.lower().find('seton hall')
    seg = t[max(0,i-2200):i+600] if i>=0 else "NO SETON HALL | len=%d | head: %s"%(len(t),t[:300])
    sys.stdout.buffer.write(("\n===== %s (%s) =====\n"%(k,u)).encode("utf-8"))
    sys.stdout.buffer.write(seg.encode("utf-8"))
    sys.stdout.buffer.write(b"\n")
