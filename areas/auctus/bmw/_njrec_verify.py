"""NJ REC registry verifier (GET-based, WAF-paced).

Input : _njrec_verify_in.txt  - one search token per line (distinctive first word(s)
        of the brokerage name). Optionally "TOKEN|refnum" to skip straight to roster.
Output: _njrec_verify_out.json - per token: matching company rows, and for each
        matched ref the roster page (phone, broker of record, agent roster count).

Both endpoints sit behind Imperva. recLicenseeSearchServlet tolerates a request every
~20-30s; licSearchResult (the roster) is much tighter - pace >= 60s and rebuild the
session on every block. Resumable: rerun to continue where it stopped.
"""
import re, json, os, time, random, sys
import requests

BASE = "https://www-dobi.nj.gov/DOBI_LicSearch"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
HERE = os.path.dirname(os.path.abspath(__file__))
INP = os.path.join(HERE, "_njrec_verify_in.txt")
OUT = os.path.join(HERE, "_njrec_verify_out.json")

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
                      "Accept-Language": "en-US,en;q=0.9",
                      "Referer": BASE + "/recSearch.jsp"})
    return s


def get(s, url, params):
    try:
        r = s.get(url, params=params, timeout=90)
    except Exception as e:
        return None
    if "Pardon Our Interruption" in r.text:
        return None
    return r.text


def search(s, token):
    h = get(s, BASE + "/recLicenseeSearchServlet",
            {"LicenseeName": token, "LicenseeRefNum": "",
             "LicenseType": "CO", "LicenseStatus": "ACTIVELY LICENSED"})
    if h is None:
        return None
    return [{"ref": m.group(1), "name": clean(m.group(2)),
             "addr": clean(m.group(5))} for m in ROW.finditer(h)]


def roster(s, ref):
    h = get(s, BASE + "/licSearchResult",
            {"callFunc": "getRECEmployeeList", "refNum": ref, "empRefnum": ref,
             "licStatus": "ACTIVELY LICENSED", "licType": "CO"})
    if h is None:
        return None
    txt = clean(re.sub(r"<br\s*/?>", "\n", h))
    d = {}
    m = re.search(r"Phone Number\(s\):\s*(.*?)\s*(?:\||-Broker|$)", txt)
    d["phones"] = re.findall(r"\d{3}-\d{3}-\d{4}", h)
    m = re.search(r"-Broker of Record-\s*\|?\s*([A-Z''\.\- ]+,[A-Z''\.\- ]+)", txt)
    d["bor"] = m.group(1).strip() if m else ""
    m = re.search(r"License Status:\s*([A-Z ]+?)\s*(\d{2}/\d{2}/\d{4})", txt)
    if m:
        d["status"], d["status_date"] = m.group(1).strip(), m.group(2)
    m = re.search(r"License Expiration:\s*(\d{2}/\d{2}/\d{4})", txt)
    d["expires"] = m.group(1) if m else ""
    m = re.search(r"Date First Licensed in NJ:\s*(\d{2}/\d{2}/\d{4})", txt)
    d["first_licensed"] = m.group(1) if m else ""
    emps = re.findall(r"getRECEmployeeList\('(\d+),(\d+),", h)
    names = re.findall(r"<td><font[^>]*>([A-Z][A-Z''\.\- ]+,\s*[A-Z][A-Z''\.\- ]*)</font></td>", h)
    d["agent_names"] = sorted(set(n.strip() for n in names if "," in n))
    d["agent_count"] = len(d["agent_names"])
    d["raw_len"] = len(h)
    return d


def main():
    tokens = [l.strip() for l in open(INP, encoding="utf-8") if l.strip() and not l.startswith("#")]
    res = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    s = mk()
    for tok in tokens:
        key = tok
        if res.get(key, {}).get("done"):
            continue
        entry = res.get(key, {"companies": [], "rosters": {}})
        if not entry["companies"]:
            for attempt in range(6):
                got = search(s, tok.split("|")[0])
                if got is not None:
                    entry["companies"] = got
                    break
                print("  [search block] %s attempt %d" % (tok, attempt + 1), flush=True)
                time.sleep(60 + 30 * attempt + random.uniform(0, 15))
                s = mk()
            time.sleep(20 + random.uniform(0, 10))
        for c in entry["companies"][:6]:
            if c["ref"] in entry["rosters"]:
                continue
            for attempt in range(6):
                r = roster(s, c["ref"])
                if r is not None:
                    entry["rosters"][c["ref"]] = r
                    print("  OK %-28s %-34s bor=%-22s agents=%d" % (
                        tok[:28], c["name"][:34], r.get("bor", "")[:22], r["agent_count"]), flush=True)
                    break
                print("  [roster block] %s/%s attempt %d" % (tok, c["ref"], attempt + 1), flush=True)
                time.sleep(75 + 45 * attempt + random.uniform(0, 20))
                s = mk()
            time.sleep(45 + random.uniform(0, 25))
        entry["done"] = True
        res[key] = entry
        json.dump(res, open(OUT, "w", encoding="utf-8"), indent=0)
    print("VERIFY DONE:", len(res), flush=True)


if __name__ == "__main__":
    main()
