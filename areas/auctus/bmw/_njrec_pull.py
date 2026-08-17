"""NJ REC / DOBI real-estate COMPANY registry puller.

Endpoint discovered 2026-08-11 (BMW run):
  POST /DOBI_LicSearch/recLicenseeSearchServlet
       LicenseeName, LicenseeRefNum, LicenseType(CO|RB|BO|SB|SP|...), LicenseStatus
  GET  /DOBI_LicSearch/LicenseeSearchResults.jsp?pager.offset=N   (session-scoped pager)
  POST /DOBI_LicSearch/licSearchResult?&callFunc=getRECEmployeeList
       refNum, empRefnum, licStatus, licType   -> phone + broker of record + agent roster

Site sits behind Imperva/Incapsula: ~5 fast requests trips a "Pardon Our Interruption"
wall. Pace >= 5s and rebuild the session on a block.
"""
import re, time, json, os, sys
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_njrec_companies.json")

ROW = re.compile(
    r"getRealEstateList\('(\d+),CO,[^']*'\) >\s*(.*?)</a></font></td>"
    r"<td><font[^>]*>(\d*)</font></td>"
    r"<td><font[^>]*>(\d+)</font></td>"
    r"<td><font[^>]*>(.*?)</font></td>", re.S)


def clean(s):
    s = re.sub(r"<br\s*/?>", "|", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"[ \t]+", " ", s).strip(" |")


def parse(html):
    return [{"ref": m.group(1), "name": clean(m.group(2)),
             "addr_block": clean(m.group(5))} for m in ROW.finditer(html)]


def blocked(txt):
    return "Pardon Our Interruption" in txt or "_Incapsula_Resource" in txt and "getRealEstateList" not in txt


def new_session():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
                      "Accept": "text/html,application/xhtml+xml"})
    s.get(BASE + "/recSearch.jsp", timeout=60)
    time.sleep(2)
    r = s.post(BASE + "/recLicenseeSearchServlet",
               data={"LicenseeName": "", "LicenseeRefNum": "",
                     "LicenseType": "CO", "LicenseStatus": "ACTIVELY LICENSED"},
               headers={"Referer": BASE + "/recSearch.jsp"}, timeout=90)
    return s, r


def main():
    rows = {}
    if os.path.exists(OUT):
        for x in json.load(open(OUT, encoding="utf-8")):
            rows[x["ref"]] = x
    s, r = new_session()
    m = re.search(r"of\s*<strong>(\d+)</strong>\s*found", r.text)
    total = int(m.group(1)) if m else 0
    print("TOTAL:", total, "| already have:", len(rows), flush=True)
    for x in parse(r.text):
        rows[x["ref"]] = x

    off, consec = 50, 0
    while off < total:
        try:
            g = s.get(BASE + "/LicenseeSearchResults.jsp", params={"pager.offset": off},
                      headers={"Referer": BASE + "/LicenseeSearchResults.jsp"}, timeout=90)
            got = parse(g.text)
        except Exception as e:
            got, g = [], None
            print("  ERR", off, e, flush=True)
        if not got:
            consec += 1
            if consec > 6:
                print("GIVING UP at offset", off, flush=True)
                break
            wait = 45 * consec
            print("  blocked at", off, "- cooling", wait, "s, rebuilding session", flush=True)
            json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
            time.sleep(wait)
            try:
                s, _ = new_session()
            except Exception as e:
                print("  session rebuild failed", e, flush=True)
            continue
        consec = 0
        for x in got:
            rows[x["ref"]] = x
        if off % 500 == 0:
            print("  offset", off, "unique", len(rows), flush=True)
            json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
        off += 50
        time.sleep(5.0)

    json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
    print("DONE. unique companies:", len(rows), "->", OUT, flush=True)


if __name__ == "__main__":
    main()
