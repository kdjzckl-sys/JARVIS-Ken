"""Autocomplete probe (YouTube ds=yt and Google web). Measures what people type, no volume.
Writes ac_raw.json and prints a summary table. Run: py -3 -I ac.py <outdir>"""
import json, sys, time, urllib.parse, urllib.request, string, datetime

OUT = sys.argv[1]
AI_WORDS = ("ai", "chatgpt", "chat gpt", "copilot", "gemini", "claude", "gpt")

SKILLS = [
    "pivot table", "vlookup", "xlookup", "excel formulas", "excel dashboard", "power query",
    "clean data in excel", "bank reconciliation", "bookkeeping", "budget in excel",
    "financial model", "write a cover letter", "write a resume", "write a business email",
    "write meeting minutes", "write a report", "respond to customer complaints",
    "sql", "data analysis", "make a presentation", "project plan", "literature review",
    "market research", "screen resumes", "content calendar", "write a press release",
    "invoice", "medical coding", "legal research", "write a proposal",
]

def ac(q, yt=True):
    params = {"client": "firefox", "q": q, "hl": "en", "gl": "us"}
    if yt:
        params["ds"] = "yt"
    url = "https://suggestqueries.google.com/complete/search?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=15) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
                return data[1]
        except Exception as e:  # noqa
            time.sleep(1.5)
    return None

def has_ai(s):
    toks = s.lower().replace("-", " ").split()
    return any(w in toks for w in ("ai", "chatgpt", "copilot", "gemini", "claude", "gpt")) or "chat gpt" in s.lower()

raw = {"measured_at": datetime.datetime.now().isoformat(timespec="seconds"), "endpoint": "suggestqueries.google.com client=firefox hl=en gl=us", "skills": {}, "expansions": {}}
rows = []
for sk in SKILLS:
    base = sk if sk.startswith(("write", "respond", "make", "clean", "screen")) else sk
    probes = {
        "yt_how_to": f"how to {sk}" if not sk.startswith(("sql", "data analysis", "market research", "bookkeeping", "invoice", "medical coding", "legal research")) else f"how to do {sk}" if sk not in ("sql",) else "how to learn sql",
        "yt_bare": sk,
        "yt_with_ai": f"{sk} with ai",
        "yt_with_chatgpt": f"{sk} with chatgpt",
        "yt_with_copilot": f"{sk} with copilot",
        "g_bare": sk,
        "g_with_ai": f"{sk} with ai",
    }
    res = {}
    for k, q in probes.items():
        res[k] = {"q": q, "s": ac(q, yt=k.startswith("yt"))}
        time.sleep(0.35)
    raw["skills"][sk] = res
    def n(k):
        s = res[k]["s"]
        return "ERR" if s is None else len(s)
    def nai(k):
        s = res[k]["s"]
        return "ERR" if s is None else sum(1 for x in s if has_ai(x))
    rows.append((sk, nai("yt_how_to"), nai("yt_bare"), n("yt_with_ai"), n("yt_with_chatgpt"), n("yt_with_copilot"), nai("g_bare"), n("g_with_ai")))

# Alphabet expansion: what do people want AI to do for them?
for stem in ["how to use chatgpt to ", "how to use ai to ", "how to use copilot to ", "chatgpt for ", "learn how to "]:
    found = []
    for ch in string.ascii_lowercase:
        s = ac(stem + ch, yt=True)
        time.sleep(0.3)
        if s:
            found.extend(s)
    raw["expansions"][stem] = found

with open(f"{OUT}/ac_raw.json", "w", encoding="utf-8") as f:
    json.dump(raw, f, indent=1, ensure_ascii=False)

print("skill | yt 'how to' sugg w/ AI word (of 10) | yt bare w/ AI | yt '+with ai' n | '+with chatgpt' n | '+with copilot' n | google bare w/ AI | google '+with ai' n")
for r in rows:
    print(" | ".join(str(x) for x in r))
