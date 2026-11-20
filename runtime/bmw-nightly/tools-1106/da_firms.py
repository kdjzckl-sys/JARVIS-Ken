"""Extract NJ/NY firm respondents from FINRA monthly Disciplinary Actions text. usage: py -3 -I da_firms.py <txt...>"""
import re, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
PAT = re.compile(r"([A-Z][A-Za-z0-9&.,' \-]{2,80}?)\s*\(\s*CRD\s*#\s*(\d+)\s*,\s*([A-Za-z .'\-]+?),\s*(New York|New Jersey)\s*\)", re.S)
for p in sys.argv[1:]:
    t = re.sub(r"\s+", " ", open(p, encoding="utf-8", errors="ignore").read())
    for m in PAT.finditer(t):
        name = m.group(1).strip(" ,.")
        tail = t[m.end():m.end()+260]
        print(f"{p[:5]} | {m.group(2)} | {name} | {m.group(3).strip()}, {m.group(4)} | {tail[:240]}")
