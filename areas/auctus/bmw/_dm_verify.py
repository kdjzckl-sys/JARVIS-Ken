import requests, re, html, time, json

UA = {"User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"),
      "Accept": "text/html,application/xhtml+xml", "Accept-Language": "en-US,en;q=0.9"}

PAGES = [
    ("LeConte Realty", "https://leconterealty.com/", ["LeConte", "Broker", "Owner", "CEO"]),
    ("LeConte Realty team", "https://leconterealty.com/meet-the-team", ["LeConte", "Broker"]),
    ("Fast Track", "https://fasttracknj.com/about", ["Kahvajian", "Broker", "Owner"]),
    ("Fast Track agents", "https://fasttracknj.com/agents", ["Kahvajian", "Broker"]),
    ("Patrick Parker", "https://www.patrickparkerrealty.com/agents/", ["Parker", "Broker", "Owner"]),
    ("Driftwood team", "https://www.driftwoodrealestatenj.com/team-members/", ["Montanti", "Broker", "Honningsvaag"]),
    ("Two River agents", "https://tworiverrealty.com/default.asp?f=meetouragents", ["VonSchondorf", "Broker"]),
    ("Petra agents", "https://petrabestrealty.com/agents/", ["Hernandez", "Broker"]),
    ("Orange Key agents", "https://www.orangekeyrealty.com/agents.php", ["Matthews", "Hillel", "Broker"]),
    ("Wood Agency", "https://woodagencyhomes.com/en/about-us-1", ["Smith", "Broker", "Manager"]),
]

s = requests.Session()
s.headers.update(UA)
out = {}
for label, url, keys in PAGES:
    print("=" * 14, label, url)
    try:
        r = s.get(url, timeout=45)
        print("   HTTP", r.status_code, len(r.text))
        if r.status_code != 200:
            continue
        t = re.sub(r"<script.*?</script>", " ", r.text, flags=re.S)
        t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
        t = re.sub(r"<[^>]+>", "|", t)
        t = re.sub(r"\|+", "|", t)
        t = re.sub(r"[ \t]+", " ", html.unescape(t))
        seen = set()
        for k in keys:
            for m in re.finditer(re.escape(k), t):
                frag = t[max(0, m.start() - 130):m.start() + 170]
                frag = re.sub(r"\s+", " ", frag).strip()
                if frag in seen:
                    continue
                seen.add(frag)
                print("   >", frag.encode("ascii", "replace").decode()[:300])
                if len(seen) > 5:
                    break
            if len(seen) > 5:
                break
        out[label] = {"url": url, "http": r.status_code}
    except Exception as e:
        print("   ERR", e)
    print()
    time.sleep(1)
json.dump(out, open("_dm_verify_out.json", "w"), indent=1)
