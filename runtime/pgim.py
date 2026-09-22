# -*- coding: utf-8 -*-
import json,re,sys,urllib.request,html
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
BASE="https://pru.wd5.myworkdayjobs.com/wday/cxs/pru/Careers"
paths=[
"/job/Newark-NJ-USA/PGIM--2027-Global-Wealth--Sales-Internship-Program_R-124802-1",
"/job/Newark-NJ-USA/PGIM--2027-Product-and-Institutional-Client--Internship-Program_R-124910-1",
"/job/Newark-NJ-USA/PGIM--2027-Operations--Internship-Program_R-124922-2",
"/job/Newark-NJ-USA/Prudential--2027-US-Businesses--Leadership-Development-Internship-Program_R-124799",
"/job/Newark-NJ-USA/Prudential--2027-Sales-Internship-Program_R-124924",
]
PAT=re.compile(r"[^.]{0,260}(graduat|sophomore|junior|class of|rising|eligib|December 202|May 202|degree)[^.]{0,260}\.",re.I)
for p in paths:
    try:
        r=urllib.request.urlopen(urllib.request.Request(BASE+p,headers={"Accept":"application/json","User-Agent":"Mozilla/5.0"}),timeout=40)
        d=json.loads(r.read())
    except Exception as e:
        print("FETCH FAIL",p,e); continue
    j=d.get("jobPostingInfo",{})
    print("="*100)
    print("TITLE:",j.get("title"))
    print("  startDate",j.get("startDate")," endDate",j.get("endDate")," timeLeft",j.get("timeLeftToApply")," canApply",j.get("canApply"))
    print("  location",j.get("location"))
    t=html.unescape(re.sub("<[^>]+>"," ",j.get("jobDescription") or ""))
    t=re.sub(r"\s+"," ",t)
    seen=set()
    for m in PAT.finditer(t):
        s=m.group(0).strip()
        if len(s)<420 and s not in seen:
            seen.add(s); print("   *",s)
