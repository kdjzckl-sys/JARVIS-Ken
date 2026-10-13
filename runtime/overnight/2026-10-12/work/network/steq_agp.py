import re, sys, json
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
t = t.replace('\\"', '"')
for m in re.finditer(r'\{"_id":"staff\.[^{}]*?\}', t):
    s = m.group(0)
    try:
        d = json.loads(s.encode().decode("unicode_escape") if False else s)
    except Exception:
        d = {k: v for k, v in re.findall(r'"(\w+)":"([^"]*)"', s)}
    dep = str(d.get("department", ""))
    if re.search(sys.argv[2], dep, re.I):
        bio = d.get("bio")
        print(d.get("name"), "|", d.get("title"), "|", dep, "|", d.get("city"), d.get("state"), "|", d.get("email"), "|", d.get("slug"), "| bio:", "Y" if bio else "N")
