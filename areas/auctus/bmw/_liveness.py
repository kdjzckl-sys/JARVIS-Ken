import requests, re, html, time, json

UA = {"User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"),
      "Accept": "text/html,application/xhtml+xml"}

SITES = {
    "J.J. Elek Realty": "https://www.jjelekrealty.com/",
    "Hallmark Realtors": "https://www.hallmarkrealtors.com/",
    "Central Property Realtors": "https://www.centralpropertyrealtors.com/",
    "Fox and Foxx Realty": "https://foxandfoxxrealty.com/",
    "On Track Realty": "https://www.ontrackrealty.com/",
    "Kurgan-Bergen Realtors": "http://kurgan-bergen.com/",
    "Rosa Agency Realty": "https://rosaagencyrealty.com/",
    "FloroStone Realty": "https://florostone.com/",
    "Your Town Realty": "https://www.yourtownhomesearch.com/",
    "Jersey Success Realty": "https://www.jerseysuccess.com/",
    "All Jersey Realty": "https://www.alljerseyhomes.net/",
    "APP Realty NJ": "https://www.apprealtynj.com/",
    "Arcadia REALTORS": "https://www.arcadiarealtors.net/",
    "Hills Realty": "https://hillsrealty.com/",
    "Wardell Realty": "https://wardellrealty.com/",
    "LeConte Realty": "https://leconterealty.com/",
    "Fast Track Real Estate": "https://fasttracknj.com/",
    "Petra Best Realty": "https://petrabestrealty.com/",
    "Orange Key Realty": "https://www.orangekeyrealty.com/",
    "Patrick Parker Realty": "https://www.patrickparkerrealty.com/",
    "Driftwood Real Estate Group": "https://www.driftwoodrealestatenj.com/",
    "Two River Realty": "https://tworiverrealty.com/",
    "Richard I. Wood Agency": "https://woodagencyhomes.com/",
}

PHONE = re.compile(r"\(?\b(\d{3})\)?[\-\.\s]?(\d{3})[\-\.\s]?(\d{4})\b")
out = {}
s = requests.Session()
s.headers.update(UA)
for name, url in SITES.items():
    rec = {"url": url}
    try:
        r = s.get(url, timeout=45, allow_redirects=True)
        rec["http"] = r.status_code
        rec["final"] = r.url
        body = r.text
        t = re.sub(r"<script.*?</script>", " ", body, flags=re.S)
        t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
        t = re.sub(r"<[^>]+>", " ", t)
        t = re.sub(r"\s+", " ", html.unescape(t))
        rec["bytes"] = len(body)
        rec["title"] = (re.search(r"<title[^>]*>(.*?)</title>", body, re.S).group(1).strip()[:80]
                        if re.search(r"<title[^>]*>(.*?)</title>", body, re.S) else "")
        rec["phones"] = sorted(set("-".join(m) for m in PHONE.findall(t)))[:6]
        low = t.lower()
        rec["parked"] = any(k in low for k in ["hugedomains", "this domain is for sale",
                                               "domain may be for sale", "godaddy.com/domainsearch",
                                               "buy this domain"])
    except Exception as e:
        rec["err"] = str(e)
    out[name] = rec
    print("%-30s %-6s %-8s parked=%s %s | %s" % (
        name[:30], rec.get("http", rec.get("err", "?")), rec.get("bytes", ""),
        rec.get("parked"), rec.get("phones", []), rec.get("title", "")[:45]))
    time.sleep(0.6)

json.dump(out, open("_liveness_out.json", "w"), indent=1)
print("saved", len(out))
