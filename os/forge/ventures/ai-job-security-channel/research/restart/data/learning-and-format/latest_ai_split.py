"""Within each channel's latest 30 uploads: median views of AI-titled vs other titles. MEASURED.
Confounded by upload age (recent videos have fewer views); read as a rough signal only."""
import json, re, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
d = json.load(open(sys.argv[1], encoding="utf-8"))
AI = re.compile(r"(?i)(?<![a-z])(ai|chatgpt|copilot|gemini|claude|gpt|agent|agents|llm|prompt|prompts|ollama|n8n)(?![a-z])")

def num(x):
    if not x:
        return None
    x = x.replace(",", "").split()[0]
    mult = 1
    if x[-1:] in "KMB":
        mult = {"K": 1e3, "M": 1e6, "B": 1e9}[x[-1]]
        x = x[:-1]
    try:
        return float(x) * mult
    except ValueError:
        return None

print("channel | latest30 median views | AI-titled n, median | other n, median | span of 30 uploads")
for h, r in d["channels"].items():
    lat = r.get("latest") or []
    if len(lat) < 5:
        continue
    a, o = [], []
    for v in lat:
        meta = v.get("meta") or []
        n = num(meta[0]) if meta else None
        if n is None:
            continue
        (a if AI.search(v.get("title") or "") else o).append(n)
    allv = a + o
    span = (lat[-1].get("meta") or ["", "?"])[-1]
    fa = f"{len(a)}, {st.median(a):,.0f}" if a else "0, n/a"
    fo = f"{len(o)}, {st.median(o):,.0f}" if o else "0, n/a"
    pop = r.get("popular") or []
    pai = sum(1 for v in pop if AI.search(v.get("title") or ""))
    print(f"{h} | {st.median(allv):,.0f} | {fa} | {fo} | {span} | popular30 AI-titled {pai}/{len(pop)}")
