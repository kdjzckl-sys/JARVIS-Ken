"""Classify alphabet-expansion autocomplete suggestions into intent buckets (first match wins).
MEASURED: the buckets and regexes are ours; counts are mechanical."""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
CATS = [
 ("job search / career", r"\b(job|jobs|resume|resumes|cv|cover letter|interview|linkedin|apply|career|hired|salary)\b"),
 ("work task (data, docs, email, office)", r"\b(analy[sz]e data|data|excel|spreadsheet|spreadsheets|email|emails|automate|automation|tasks?|summari[sz]e|notes|meeting|meetings|report|reports|research|translate documents|presentation|presentations|powerpoint|word|outlook|teams|slides|productive|work|workflow|document|documents|pdf|proposal|bookkeeping|accounting|invoice|invoices|sql|code|coding|program|programming|website|app|apps)\b"),
 ("study / school", r"\b(study|homework|exam|exams|essay|essays|test|quiz|learn|upsc|jee|math|college|students?)\b"),
 ("money / trading / business", r"\b(money|stocks?|trade|trading|invest|crypto|forex|business|clients|leads|sell|ebay|credit|debt|options|bet)\b"),
 ("content / creative / media", r"\b(image|images|video|videos|photo|photos|pictures?|youtube|tiktok|instagram|logo|poster|flyer|design|music|song|songs|book|novel|script|art|animation|thumbnail|shorts|content|social media)\b"),
]
out = {}
for stem, lst in d["expansions"].items():
    u = []
    for s in lst:
        if s not in u and s.startswith(stem.strip()):
            u.append(s)
    counts = {c: 0 for c, _ in CATS}
    counts["other / personal"] = 0
    ex = {c: [] for c in counts}
    for s in u:
        tail = s[len(stem):]
        for c, rx in CATS:
            if re.search(rx, tail):
                counts[c] += 1
                ex[c].append(tail)
                break
        else:
            counts["other / personal"] += 1
            ex["other / personal"].append(tail)
    print(f"## '{stem}' unique suggestions starting with stem: {len(u)}")
    for c, n in counts.items():
        print(f"  {c}: {n} ({100*n/max(1,len(u)):.0f}%)  e.g. {'; '.join(ex[c][:10])}")
