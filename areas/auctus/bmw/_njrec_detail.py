"""NJ REC detail fetcher -- per-company license record.

Given a name prefix or a refNum, returns the state's own record for that
brokerage: license status + STATUS DATE, EXPIRATION DATE, DATE FIRST LICENSED
IN NJ, office phone, and the named Broker of Record.

Those dates are the point. A CO license first issued inside 18 months = a
brand-new brokerage entity. A status date inside 18 months on an old license =
a reinstatement or a Broker-of-Record change. Both are dated, state-sourced
buying signals -- the thing the 2026-08-11 run could not produce.

Usage:  python _njrec_detail.py NAME1 NAME2 ...
        python _njrec_detail.py --ref 1756922 2671699
Output: _njrec_detail_out.json (accumulates; safe to re-run)
"""
import re, sys, os, json, time, random
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_njrec_detail_out.json")

ROW = re.compile(
    r"getRealEstateList\('(\d+),([A-Z]{2}),[^']*'\)\s*>(.*?)</a></font></td>"
    r"<td><font[^>]*>(\d*)</font></td>"
    r"<td><font[^>]*>(\d+)</font></td>"
    r"<td><font[^>]*>(.*?)</font></td>", re.S)


def clean(s):
    s = re.sub(r"<br\s*/?>", "|", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"\s+", " ", s).strip(" |")


def session():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
                      "Accept": "text/html,application/xhtml+xml"})
    s.get(BASE + "/recSearch.jsp", timeout=60)
    time.sleep(3)
    return s


def pace():
    time.sleep(12 + random.uniform(0, 6))


def search(s, name, lictype="CO"):
    r = s.post(BASE + "/recLicenseeSearchServlet",
               data={"LicenseeName": name, "LicenseeRefNum": "",
                     "LicenseType": lictype, "LicenseStatus": "ACTIVELY LICENSED"},
               headers={"Referer": BASE + "/recSearch.jsp"}, timeout=90)
    if "Pardon Our Interruption" in r.text:
        return None
    return [{"ref": m.group(1), "lic": m.group(2), "name": clean(m.group(3)),
             "addr": clean(m.group(6))} for m in ROW.finditer(r.text)]


def detail(s, ref, lictype="CO"):
    r = s.get(BASE + "/licSearchResult",
              params={"callFunc": "getRECEmployeeList", "refNum": ref,
                      "empRefnum": ref, "licStatus": "ACTIVELY LICENSED",
                      "licType": lictype},
              headers={"Referer": BASE + "/LicenseeSearchResults.jsp"}, timeout=90)
    if "Pardon Our Interruption" in r.text:
        return None
    b = r.text.find("<body")
    txt = clean(r.text[b:])
    out = {"raw": txt}
    for key, pat in [
        ("status", r"License Status:\s*([A-Z ]+?)\s*(\d{2}/\d{2}/\d{4})"),
        ("expires", r"License Expiration:\s*(\d{2}/\d{2}/\d{4})"),
        ("first_licensed", r"Date First Licensed in NJ:\s*([^-]*?)\s*-Business"),
        ("phone", r"Phone Number\(s\):\s*([\d\-, ]+)"),
        ("bor", r"-Broker of Record-\s*(.*?)\s*$"),
    ]:
        m = re.search(pat, txt)
        if m:
            out[key] = m.group(1).strip() if key != "status" else m.group(1).strip()
            if key == "status":
                out["status_date"] = m.group(2)
    return out


def main():
    args = sys.argv[1:]
    by_ref = False
    if args and args[0] == "--ref":
        by_ref, args = True, args[1:]
    store = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    s = session()
    for a in args:
        try:
            if by_ref:
                targets = [{"ref": a, "lic": "CO", "name": "(by ref)", "addr": ""}]
            else:
                targets = search(s, a)
                pace()
                if targets is None:
                    print("BLOCKED on search %s -- stopping" % a, flush=True)
                    break
                if not targets:
                    print("%s -> NO MATCH" % a, flush=True)
                    store[a] = {"query": a, "no_match": True}
                    continue
            for t in targets[:4]:
                d = detail(s, t["ref"], t["lic"])
                pace()
                if d is None:
                    print("BLOCKED on detail %s -- stopping" % t["ref"], flush=True)
                    json.dump(store, open(OUT, "w", encoding="utf-8"), indent=1)
                    return
                rec = dict(t)
                rec["query"] = a
                rec.update({k: v for k, v in d.items() if k != "raw"})
                store[t["ref"]] = rec
                print("%-34s | %-28s | status %s %s | exp %s | first %s | %s | BoR %s" % (
                    a[:34], t["name"][:28], rec.get("status", "?"),
                    rec.get("status_date", "?"), rec.get("expires", "?"),
                    rec.get("first_licensed", "?")[:24], rec.get("phone", "?"),
                    rec.get("bor", "?")), flush=True)
                json.dump(store, open(OUT, "w", encoding="utf-8"), indent=1)
        except Exception as e:
            print("ERR %s %s" % (a, e), flush=True)
    json.dump(store, open(OUT, "w", encoding="utf-8"), indent=1)
    print("saved %d records -> %s" % (len(store), OUT), flush=True)


if __name__ == "__main__":
    main()
