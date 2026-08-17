"""NJ REC / DOBI real-estate COMPANY registry puller -- 2026-08-12 rebuild.

Fix vs _njrec_pull.py: hard throttle (12s +/- jitter), checkpoint EVERY page to
disk so a mid-run Imperva ban costs nothing already fetched, and a long cool-off
with session rebuild instead of a fast retry loop.

Endpoints (unchanged, re-proven 2026-08-12 through a real browser session first):
  POST /DOBI_LicSearch/recLicenseeSearchServlet
       LicenseeName, LicenseeRefNum, LicenseType(CO|RB|BO|SB|SP), LicenseStatus
  GET  /DOBI_LicSearch/LicenseeSearchResults.jsp?pager.offset=N   (session-scoped)
"""
import re, time, json, os, random, sys
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
LICTYPE = sys.argv[1] if len(sys.argv) > 1 else "CO"
OUT = os.path.join(HERE, "_njrec_companies_2026-08-12_%s.json" % LICTYPE)

ROW = re.compile(
    r"getRealEstateList\('(\d+),([A-Z]{2}),[^']*'\)\s*>(.*?)</a></font></td>"
    r"<td><font[^>]*>(\d*)</font></td>"
    r"<td><font[^>]*>(\d+)</font></td>"
    r"<td><font[^>]*>(.*?)</font></td>", re.S)


def clean(s):
    s = re.sub(r"<br\s*/?>", "|", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"[ \t]+", " ", s).strip(" |")


def parse(html):
    return [{"ref": m.group(1), "lic": m.group(2), "name": clean(m.group(3)),
             "addr": clean(m.group(6))} for m in ROW.finditer(html)]


def new_session():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9",
                      "Accept": "text/html,application/xhtml+xml"})
    s.get(BASE + "/recSearch.jsp", timeout=60)
    time.sleep(4)
    r = s.post(BASE + "/recLicenseeSearchServlet",
               data={"LicenseeName": "", "LicenseeRefNum": "",
                     "LicenseType": LICTYPE, "LicenseStatus": "ACTIVELY LICENSED"},
               headers={"Referer": BASE + "/recSearch.jsp"}, timeout=90)
    return s, r


def save(rows):
    tmp = OUT + ".tmp"
    json.dump(list(rows.values()), open(tmp, "w", encoding="utf-8"), indent=0)
    os.replace(tmp, OUT)


def main():
    rows = {}
    if os.path.exists(OUT):
        for x in json.load(open(OUT, encoding="utf-8")):
            rows[x["ref"]] = x
    s, r = new_session()
    m = re.search(r"of\s*<strong>(\d+)</strong>", r.text)
    total = int(m.group(1)) if m else 0
    print("TYPE %s TOTAL: %d | resume with %d" % (LICTYPE, total, len(rows)), flush=True)
    for x in parse(r.text):
        rows[x["ref"]] = x
    save(rows)

    off, consec = 50, 0
    while off < total:
        try:
            g = s.get(BASE + "/LicenseeSearchResults.jsp",
                      params={"pager.offset": off},
                      headers={"Referer": BASE + "/LicenseeSearchResults.jsp"},
                      timeout=90)
            got = [] if "Pardon Our Interruption" in g.text else parse(g.text)
        except Exception as e:
            got = []
            print("  ERR %d %s" % (off, e), flush=True)
        if not got:
            consec += 1
            save(rows)
            if consec > 5:
                print("GIVING UP at offset %d with %d rows" % (off, len(rows)), flush=True)
                break
            wait = 90 * consec
            print("  blocked at %d - cooling %ds, rebuilding session" % (off, wait), flush=True)
            time.sleep(wait)
            try:
                s, _ = new_session()
            except Exception as e:
                print("  session rebuild failed: %s" % e, flush=True)
            continue
        consec = 0
        for x in got:
            rows[x["ref"]] = x
        save(rows)          # checkpoint EVERY page
        if off % 500 == 0:
            print("  offset %d unique %d" % (off, len(rows)), flush=True)
        off += 50
        time.sleep(12 + random.uniform(0, 6))

    save(rows)
    print("DONE %s. unique: %d -> %s" % (LICTYPE, len(rows), OUT), flush=True)


if __name__ == "__main__":
    main()
