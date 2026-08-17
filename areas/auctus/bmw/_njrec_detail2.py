"""Paced NJ REC detail fetcher with Imperva cool-off + session rebuild."""
import re,sys,os,json,time,random,requests
BASE="https://www-dobi.nj.gov/DOBI_LicSearch"
UA=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,"_njrec_detail_out.json")
ROW=re.compile(r"getRealEstateList\('(\d+),([A-Z]{2}),[^']*'\)\s*>(.*?)</a></font></td>"
  r"<td><font[^>]*>(\d*)</font></td><td><font[^>]*>(\d+)</font></td><td><font[^>]*>(.*?)</font></td>",re.S)
def clean(s):
    s=re.sub(r"<br\s*/?>","|",s); s=re.sub(r"<[^>]+>"," ",s)
    s=s.replace("&nbsp;"," ").replace("&amp;","&").replace("&#39;","'")
    return re.sub(r"\s+"," ",s).strip(" |")
def session():
    s=requests.Session(); s.headers.update({"User-Agent":UA,"Accept-Language":"en-US,en;q=0.9",
        "Accept":"text/html,application/xhtml+xml"})
    s.get(BASE+"/recSearch.jsp",timeout=60); time.sleep(4); return s
S=[session()]
def pace(): time.sleep(22+random.uniform(0,14))
def guarded(fn):
    for attempt in range(3):
        try: r=fn(S[0])
        except Exception as e: r=None; print("  net err",e,flush=True)
        if r is not None and "Pardon Our Interruption" not in r.text: return r
        w=120*(attempt+1); print("  BLOCKED - cooling %ds + new session"%w,flush=True)
        time.sleep(w)
        try: S[0]=session()
        except Exception as e: print("  rebuild fail",e,flush=True)
    return None
def search(name,lt="CO"):
    r=guarded(lambda s:s.post(BASE+"/recLicenseeSearchServlet",
        data={"LicenseeName":name,"LicenseeRefNum":"","LicenseType":lt,"LicenseStatus":"ACTIVELY LICENSED"},
        headers={"Referer":BASE+"/recSearch.jsp"},timeout=90))
    if r is None: return None
    return [{"ref":m.group(1),"lic":m.group(2),"name":clean(m.group(3)),"addr":clean(m.group(6))} for m in ROW.finditer(r.text)]
def detail(ref,lt="CO"):
    r=guarded(lambda s:s.get(BASE+"/licSearchResult",params={"callFunc":"getRECEmployeeList","refNum":ref,
        "empRefnum":ref,"licStatus":"ACTIVELY LICENSED","licType":lt},
        headers={"Referer":BASE+"/LicenseeSearchResults.jsp"},timeout=90))
    if r is None: return None
    txt=clean(r.text[r.text.find("<body"):]); out={"raw":txt[:1400]}
    for k,p in [("status",r"License Status:\s*([A-Z ]+?)\s*(\d{2}/\d{2}/\d{4})"),
                ("expires",r"License Expiration:\s*(\d{2}/\d{2}/\d{4})"),
                ("first_licensed",r"Date First Licensed in NJ:\s*(\d{2}/\d{2}/\d{4})"),
                ("phone",r"Phone Number\(s\):\s*([\d\-, ]+)"),
                ("bor",r"-Broker of Record-\s*(.*?)\s*$")]:
        m=re.search(p,txt)
        if m:
            out[k]=m.group(1).strip()
            if k=="status": out["status_date"]=m.group(2)
    return out
def main():
    store=json.load(open(OUT,encoding="utf-8")) if os.path.exists(OUT) and os.path.getsize(OUT)>3 else {}
    for a in sys.argv[1:]:
        ts=search(a); pace()
        if ts is None: print("%s -> GAVE UP (blocked)"%a,flush=True); continue
        if not ts: print("%s -> NO MATCH"%a,flush=True); store["q:"+a]={"no_match":True}; continue
        for t in ts[:3]:
            d=detail(t["ref"],t["lic"]); pace()
            if d is None: print("  detail blocked %s"%t["ref"],flush=True); continue
            rec=dict(t); rec["query"]=a; rec.update({k:v for k,v in d.items() if k!="raw"}); rec["raw"]=d["raw"]
            store[t["ref"]]=rec
            print("%-30s | %-30s | %s %s | exp %s | first %s | %s | BoR %s"%(a[:30],t["name"][:30],
                rec.get("status","?"),rec.get("status_date","?"),rec.get("expires","?"),
                rec.get("first_licensed","?"),rec.get("phone","?"),rec.get("bor","?")),flush=True)
            json.dump(store,open(OUT,"w",encoding="utf-8"),indent=1)
    json.dump(store,open(OUT,"w",encoding="utf-8"),indent=1); print("saved %d"%len(store),flush=True)
main()
