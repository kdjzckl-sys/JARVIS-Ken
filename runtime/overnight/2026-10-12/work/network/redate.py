"""Re-date specific batch items: outbox JSON planned + contact frontmatter + slip note. Bodies are then
re-synced (DAYS recomputed) by patch_bodies.py. Usage: python -I redate.py slug=YYYY-MM-DD ..."""
import json, sys, re, glob
J = "C:/Users/lionelke/Downloads/JARVIS"
OUTP = J + "/areas/network/outbox/2026-10-12-st-new-targets.json"
NL = chr(10)
load = {}
for f in glob.glob(J + "/areas/network/contacts/*.md"):
    t = open(f, encoding="utf-8", errors="ignore").read(3000)
    if re.search(r"^network:\s*s-and-t", t, re.M):
        m = re.search(r"^next_touch:\s*\"?(\d{4}-\d{2}-\d{2})", t, re.M)
        if m:
            load[m.group(1)] = load.get(m.group(1), 0) + 1
p = json.load(open(OUTP, encoding="utf-8"))
for arg in sys.argv[1:]:
    slug, new = arg.split("=")
    e = [x for x in p["emails"] if x["id"] == slug][0]
    old = e["planned"]
    print(slug, old, "->", new, "| s-and-t load on new date before move:", load.get(new, 0))
    path = J + "/areas/network/contacts/" + slug + ".md"
    t = open(path, encoding="utf-8").read()
    t = t.replace("planned_first_touch: " + old, "planned_first_touch: " + new)
    t = t.replace("next_touch: " + old + "   #", "next_touch: " + new + "   #")
    t = t.replace("If the send slips past " + old, "If the send slips past " + new)
    open(path, "w", encoding="utf-8", newline=NL).write(t)
    e["planned"] = new
json.dump(p, open(OUTP, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
