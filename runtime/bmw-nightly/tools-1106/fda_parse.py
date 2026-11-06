"""Parse FINRA Disciplinary Actions Online result pages -> firm respondents.
usage: py -3 -I fda_parse.py <html files...>"""
import html
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
NL = chr(10)
FIRM = re.compile(r"(LLC|L\.L\.C|Inc\b|Inc\.|Corp|Corporation|Company|L\.P\.|LP\b|Ltd|Limited|Securities|Capital|Partners|Group|Markets|Financial|Clearing|Trading)", re.I)
DOCTYPES = ("AWCs (Letters of Acceptance, Waiver, and Consent)", "Complaints", "OHO Decisions", "NAC Decisions",
            "Orders Accepting Offers of Settlement", "SEC Decisions", "Temporary Cease and Desist Orders",
            "Court of Appeals")

seen = set()
for path in sys.argv[1:]:
    t = open(path, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
    t = html.unescape(re.sub(r"<[^>]+>", NL, t))
    toks = [x.strip() for x in t.split(NL) if x.strip()]
    for i, tok in enumerate(toks):
        if tok in DOCTYPES and i + 2 < len(toks):
            # respondents follow until a date token
            j = i + 1
            names = []
            while j < len(toks) and not re.fullmatch(r"[0-9]{2}/[0-9]{2}/[0-9]{4}", toks[j]) and j < i + 8:
                names.append(toks[j])
                j += 1
            date = toks[j] if j < len(toks) else "?"
            case = toks[j + 1] if j + 1 < len(toks) else "?"
            for n in names:
                if FIRM.search(n) and (n, date) not in seen:
                    seen.add((n, date))
                    print(f"{date} | {tok[:4]} | {n} | case {case}")
