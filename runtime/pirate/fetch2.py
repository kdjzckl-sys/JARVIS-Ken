import re,html,subprocess,sys
urls={
 "harnischfeger":"https://www.pgim.com/us/en/institutional/about/biographies/fixed-income/andrew-harnischfeger-cfa",
 "horbacz":"https://www.pgim.com/us/en/institutional/about/biographies/fixed-income/gary-horbacz-cfa",
 "mak":"https://www.pgim.com/us/en/institutional/about/biographies/fixed-income/johnny-mak",
 "mak2":"https://www.pgim.com/us/en/intermediary/about-us/biographies/investments/johnny-mak",
}
for k,u in urls.items():
    subprocess.run(["curl","-sL","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64)","-o",k+".html",u])
    t=open(k+".html",encoding="utf-8",errors="ignore").read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    i=t.lower().find('seton hall')
    seg = t[max(0,i-1400):i+400] if i>=0 else "NO SETON HALL | len=%d"%len(t)
    sys.stdout.buffer.write(("\n===== %s =====\n%s\n"%(k,seg)).encode("utf-8"))
