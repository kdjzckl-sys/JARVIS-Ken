"""Enumerate the NJ REC company registry by name-prefix POST (pager is Incapsula-walled).

POST /DOBI_LicSearch/recLicenseeSearchServlet returns the FIRST 50 matches for a
name-prefix + LicenseType=CO + LicenseStatus=ACTIVELY LICENSED, and reports the true
total. Prefixes whose total > 50 are expanded one character deeper. No pager needed.
"""
import re, json, os, time, sys
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_njrec_companies.json")
DONE = os.path.join(HERE, "_njrec_prefix_done.json")

CHILD = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 '&-."
ROW = re.compile(
    r"getRealEstateList\('(\d+),CO,[^']*'\) >\s*(.*?)</a></font></td>"
    r"<td><font[^>]*>(\d*)</font></td><td><font[^>]*>(\d+)</font></td>"
    r"<td><font[^>]*>(.*?)</font></td>", re.S)


def clean(s):
    s = re.sub(r"<br\s*/?>", "|", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"[ \t]+", " ", s).strip(" |")


def mk():
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept": "text/html,application/xhtml+xml",
                      "Accept-Language": "en-US,en;q=0.9"})
    s.get(BASE + "/recSearch.jsp", timeout=60)
    return s


def query(s, pref):
    r = s.post(BASE + "/recLicenseeSearchServlet",
               data={"LicenseeName": pref, "LicenseeRefNum": "",
                     "LicenseType": "CO", "LicenseStatus": "ACTIVELY LICENSED"},
               headers={"Referer": BASE + "/recSearch.jsp"}, timeout=90)
    if "Pardon Our Interruption" in r.text:
        return None, None
    m = re.search(r"of\s*<strong>(\d+)</strong>\s*found", r.text)
    total = int(m.group(1)) if m else 0
    rows = [{"ref": g.group(1), "name": clean(g.group(2)), "addr_block": clean(g.group(5))}
            for g in ROW.finditer(r.text)]
    if not rows and "No records" not in r.text and total:
        return None, None
    return total, rows


def main():
    rows = {}
    if os.path.exists(OUT):
        for x in json.load(open(OUT, encoding="utf-8")):
            rows[x["ref"]] = x
    done = set(json.load(open(DONE, encoding="utf-8"))) if os.path.exists(DONE) else set()

    queue = [a + b for a in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789" for b in CHILD.strip()]
    queue = [q for q in queue if q not in done]
    s = mk()
    fails = 0
    processed = 0
    while queue:
        pref = queue.pop(0)
        total, got = query(s, pref)
        if total is None:
            fails += 1
            queue.insert(0, pref)
            wait = min(300, 40 * fails)
            print("  BLOCKED on '%s' - cooling %ds (have %d)" % (pref, wait, len(rows)), flush=True)
            json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
            json.dump(sorted(done), open(DONE, "w", encoding="utf-8"))
            time.sleep(wait)
            try:
                s = mk()
            except Exception:
                pass
            if fails > 12:
                print("ABORT - persistent block", flush=True)
                break
            continue
        fails = 0
        for x in got:
            rows[x["ref"]] = x
        done.add(pref)
        if total > 50:
            queue = [pref + c for c in CHILD] + queue
            print("  '%s' total=%d -> expanding" % (pref, total), flush=True)
        processed += 1
        if processed % 25 == 0:
            print("  %d prefixes done | unique=%d | queue=%d" % (processed, len(rows), len(queue)), flush=True)
            json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
            json.dump(sorted(done), open(DONE, "w", encoding="utf-8"))
        time.sleep(3.0)

    json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
    json.dump(sorted(done), open(DONE, "w", encoding="utf-8"))
    print("DONE unique=%d prefixes=%d" % (len(rows), len(done)), flush=True)


if __name__ == "__main__":
    main()
