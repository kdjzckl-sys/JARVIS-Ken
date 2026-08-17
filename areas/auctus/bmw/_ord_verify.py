import requests, re, zlib, html, time, json

UA = {"User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")}
s = requests.Session()
s.headers.update(UA)

BS = "\\\\"
PAR = re.compile(rb"\(((?:[^()" + BS.encode() + rb"]|" + BS.encode() + rb".)*)\)")
STREAM = re.compile(rb"stream\r?\n(.*?)endstream", re.S)

# municipality code -> list of ordinance labels to verify
WANT = {
    "HA1233": ["2598"],                 # Hasbrouck Heights - Property Maintenance
    "HI2786": ["26-2132"],              # Highland Park - UCC + Property Maintenance
    "LO1625": ["O-16-26"],              # Long Branch - IPMC 2021
    "AL0255": ["26-06", "26-16"],       # Allendale
    "CR0806": ["26-40-1696"],           # Cresskill new laws
    "LI4062": ["70-4"],                 # Linden - Rental Property
    "AB4052": ["6-2026"],               # Aberdeen - Property Maintenance
    "MA1543": ["2026-02"],              # Matawan - Property Maintenance
    "MI0642": ["26-1590"],              # Milltown - Building and Housing
    "MI0188": ["2160"],                 # Middlesex Boro - Property Maintenance
    "BE0284": ["2026-2042"],            # Bernardsville - Building and Housing
    "BL0918": ["26-4", "26-18"],        # Bloomfield - Property Maintenance
    "EA0647": ["19-2026"],              # East Orange - Housing Standards
    "HO2064": ["O-26-16"],              # Howell - Housing Code / Rental
    "FA1754": ["2791-2026", "2798-2026"],  # Fair Lawn - Schedule of Fees
    "PA1376": ["2026-11"],              # Paramus - Fees Ch A460
    "MO0150": ["2026-1594"],            # Montvale - UCC fees
    "WO0158": ["26-12"],                # Woodcliff Lake - Property Maintenance
    "HA1010": ["5-2026"],               # Hanover - Fees/Fire Prev/Property Maint
}

KEY = re.compile(r"sold|sale|resale|transfer of (?:title|ownership)|change of occupancy|"
                 r"certificate of (?:continued )?occupancy|fee schedule|inspection", re.I)


def pdftext(url, referer):
    r = s.get(url, timeout=60, headers={"Referer": referer})
    if r.status_code != 200 or r.content[:4] != b"%PDF":
        return None
    out = []
    for m in STREAM.finditer(r.content):
        try:
            d = zlib.decompress(m.group(1))
        except Exception:
            continue
        for t in PAR.findall(d):
            out.append(t.decode("latin-1"))
    j = " ".join(out).replace("\\(", "(").replace("\\)", ")")
    return re.sub(r"\s+", " ", j)


results = {}
for code, labels in WANT.items():
    lawsurl = "https://ecode360.com/%s/laws" % code
    try:
        r = s.get(lawsurl, timeout=45)
    except Exception as e:
        print(code, "ERR", e)
        continue
    blocks = re.split(r"(?=<tr)", r.text)
    for b in blocks:
        t = re.sub(r"<[^>]+>", " ", b)
        t = re.sub(r"\s+", " ", html.unescape(t)).strip()
        for lab in labels:
            if re.search(r"No\.\s*" + re.escape(lab) + r"\b", t):
                h = re.search(r'href="([^"]+\.pdf[^"]*)"', b)
                if not h:
                    continue
                u = "https://ecode360.com" + h.group(1)
                txt = pdftext(u, lawsurl)
                key = "%s|%s" % (code, lab)
                results[key] = {"row": t[:130], "pdf": u,
                                "text": (txt or "")[:1200], "relevant": bool(txt and KEY.search(txt[:2500]))}
                print("=" * 12, code, lab, "REL" if results[key]["relevant"] else "no")
                print("   row:", t[:120].encode("ascii","replace").decode())
                print("   ", (txt or "PDF-EXTRACT-FAILED")[:850].encode("ascii","replace").decode())
                print()
                time.sleep(1)
    time.sleep(1)

json.dump(results, open("_ord_verify_out.json", "w"), indent=1)
print("saved", len(results))
