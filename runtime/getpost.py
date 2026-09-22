# -*- coding: utf-8 -*-
import json,re,sys,urllib.request,html
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
B="https://pru.wd5.myworkdayjobs.com/wday/cxs/pru/Careers"
for name,p in [("pgim-credit-externship","/job/Newark-NJ-USA/PGIM--2027-Public-and-Private-Credit--Sophomore-Externship-Program_R-124932-2"),
               ("pgim-real-estate-externship","/job/Newark-NJ-USA/PGIM--2027-Real-Estate--Sophomore-Externship-Program_R-124904-2")]:
    d=json.loads(urllib.request.urlopen(urllib.request.Request(B+p,headers={"Accept":"application/json","User-Agent":"Mozilla/5.0"}),timeout=40).read())
    j=d.get("jobPostingInfo",{})
    t=html.unescape(re.sub("<[^>]+>","\n",j.get("jobDescription") or ""))
    t=re.sub(r"\n\s*\n+","\n",t).strip()
    out="areas/career/postings/%s.txt"%name
    open(out,"w",encoding="utf-8").write((j.get("title") or "")+"\n\n"+t)
    print("wrote",out,len(t),"chars")
