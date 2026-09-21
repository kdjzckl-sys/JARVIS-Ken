import re,html,subprocess,sys
urls={
 "niland":"https://www.pgim.com/us/en/borrower/about/biographies/fixed-income/daniel-niland-cfa",
 "horbacz_au":"https://www.pgim.com/au/en/institutional/about/biographies/fixed-income/gary-horbacz-cfa",
 "mak_au":"https://www.pgim.com/au/en/institutional/about/biographies/fixed-income/johnny-mak",
 "wainer":"https://www.pgim.com/us/en/borrower/about-us/biographies/real-estate/lauren-wainer",
}
for k,u in urls.items():
    subprocess.run(["curl","-sL","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64)","-o",k+".html",u])
    t=open(k+".html",encoding="utf-8",errors="ignore").read()
    t=re.sub(r'<script.*?</script>','',t,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    i=t.lower().find('seton hall')
    seg = t[max(0,i-1500):i+300] if i>=0 else "NO SETON HALL | len=%d"%len(t)
    sys.stdout.buffer.write(("\n===== %s =====\n%s\n"%(k,seg)).encode("utf-8"))
