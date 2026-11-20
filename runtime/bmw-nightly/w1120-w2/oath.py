import sys, json, os, subprocess, urllib.request, urllib.parse, re
ua = os.environ["SEC_USER_AGENT"]
here = os.path.dirname(os.path.abspath(__file__))
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": ua}), timeout=40).read()
for name in sys.argv[1:]:
    q = urllib.parse.urlencode({"q": '"%s"' % name, "forms": "X-17A-5", "dateRange": "custom", "startdt": "2025-06-01", "enddt": "2026-11-20"})
    try:
        d = json.loads(get("https://efts.sec.gov/LATEST/search-index?" + q))
    except Exception as e:
        print("##", name, "search err", e); continue
    best = None
    for h in d["hits"]["hits"]:
        s = h["_source"]
        dn = (s.get("display_names") or [""])[0].upper()
        if name.upper().split()[0] in dn:
            if best is None or s["file_date"] > best[0]:
                best = (s["file_date"], h["_id"], s["ciks"][0], s["adsh"], dn)
    if not best:
        print("##", name, "no filing"); continue
    fd, _id, cik, adsh, dn = best
    fn = _id.split(":")[1]
    url = "https://www.sec.gov/Archives/edgar/data/%d/%s/%s" % (int(cik), adsh.replace("-", ""), fn)
    out = os.path.join(here, re.sub(r"\W+", "_", name))
    try:
        open(out + (".xml" if url.endswith("xml") else ".pdf"), "wb").write(get(url))
        subprocess.run(["C:/Program Files/Git/mingw64/bin/pdftotext.exe", "-layout", out + ".pdf", out + ".txt"]) if url.endswith("pdf") else open(out + ".txt","w").write(open(out + ".xml",errors="ignore").read())
        t = open(out + ".txt", errors="ignore").read()
    except Exception as e:
        print("##", name, "dl err", e, url); continue
    print("##", name, fd, dn, url)
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    for i, l in enumerate(lines):
        if re.search(r"PERSON TO CONTACT|OATH OR AFFIRM", l, re.I):
            print("\n".join(lines[i:i + 9])[:700])
            print("..")
