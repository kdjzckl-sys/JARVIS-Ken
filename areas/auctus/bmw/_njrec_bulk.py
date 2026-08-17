"""Slow resumable bulk pull of the NJ REC company registry via the session pager.

Per session: GET recSearch.jsp -> GET recLicenseeSearchServlet (the search) -> up to
3 pager GETs, then rebuild. Imperva tolerates roughly 4-5 requests per session.
Resumable: offsets already captured are recorded in _njrec_bulk_offsets.json.
"""
import re, json, os, time, random
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_njrec_companies.json")
OFFS = os.path.join(HERE, "_njrec_bulk_offsets.json")
TOTAL = 5151

ROW = re.compile(
    r"getRealEstateList\('(\d+),CO,[^']*'\) >\s*(.*?)</a></font></td>"
    r"<td><font[^>]*>(\d*)</font></td><td><font[^>]*>(\d+)</font></td>"
    r"<td><font[^>]*>(.*?)</font></td>", re.S)


def clean(s):
    s = re.sub(r"<br\s*/?>", "|", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("&nbsp;", " ").replace("&amp;", "&").replace("&#39;", "'")
    return re.sub(r"[ \t]+", " ", s).strip(" |")


def parse(h):
    return [{"ref": m.group(1), "name": clean(m.group(2)), "addr_block": clean(m.group(5))}
            for m in ROW.finditer(h)]


def session_pages(offsets):
    """Build a fresh session, run the search, then pull the given offsets."""
    out = []
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept": "text/html,application/xhtml+xml",
                      "Accept-Language": "en-US,en;q=0.9"})
    s.get(BASE + "/recSearch.jsp", timeout=60)
    time.sleep(4 + random.uniform(0, 3))
    r = s.get(BASE + "/recLicenseeSearchServlet",
              params={"LicenseeName": "", "LicenseeRefNum": "",
                      "LicenseType": "CO", "LicenseStatus": "ACTIVELY LICENSED"},
              headers={"Referer": BASE + "/recSearch.jsp"}, timeout=90)
    if "Pardon Our Interruption" in r.text:
        return None
    out.append((0, parse(r.text)))
    for off in offsets:
        time.sleep(14 + random.uniform(0, 8))
        g = s.get(BASE + "/LicenseeSearchResults.jsp", params={"pager.offset": off},
                  headers={"Referer": BASE + "/LicenseeSearchResults.jsp"}, timeout=90)
        if "Pardon Our Interruption" in g.text:
            break
        rows = parse(g.text)
        if not rows:
            break
        out.append((off, rows))
    return out


def main():
    rows = {}
    if os.path.exists(OUT):
        for x in json.load(open(OUT, encoding="utf-8")):
            rows[x["ref"]] = x
    done = set(json.load(open(OFFS, encoding="utf-8"))) if os.path.exists(OFFS) else set()
    done.add(0)
    todo = [o for o in range(50, TOTAL, 50) if o not in done]
    print("offsets remaining:", len(todo), "| rows so far:", len(rows), flush=True)
    misses = 0
    while todo:
        batch, todo = todo[:3], todo[3:]
        res = session_pages(batch)
        if not res:
            misses += 1
            todo = batch + todo
            print("  session blocked (%d) - cooling" % misses, flush=True)
            time.sleep(min(420, 90 * misses) + random.uniform(0, 30))
            if misses > 14:
                print("ABORT persistent block", flush=True)
                break
            continue
        got = 0
        for off, rr in res:
            if off:
                done.add(off)
            for x in rr:
                rows[x["ref"]] = x
            got += len(rr)
        # offsets in the batch we did not reach go back on the queue
        reached = {o for o, _ in res}
        todo = [o for o in batch if o not in reached] + todo
        misses = 0
        json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
        json.dump(sorted(done), open(OFFS, "w", encoding="utf-8"))
        print("  batch %s -> +%d rows | unique=%d | left=%d" % (batch, got, len(rows), len(todo)), flush=True)
        time.sleep(30 + random.uniform(0, 20))
    json.dump(list(rows.values()), open(OUT, "w", encoding="utf-8"), indent=0)
    json.dump(sorted(done), open(OFFS, "w", encoding="utf-8"))
    print("BULK DONE unique=%d offsets=%d" % (len(rows), len(done)), flush=True)


if __name__ == "__main__":
    main()
