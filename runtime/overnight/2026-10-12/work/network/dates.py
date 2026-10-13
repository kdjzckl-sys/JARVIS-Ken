import glob, re, datetime as dt
J = "C:/Users/lionelke/Downloads/JARVIS"
load = {}
for f in glob.glob(J + "/areas/network/contacts/*.md"):
    t = open(f, encoding="utf-8", errors="ignore").read(3000)
    if re.search(r"^network:\s*s-and-t", t, re.M):
        m = re.search(r"^next_touch:\s*\"?(\d{4}-\d{2}-\d{2})", t, re.M)
        if m:
            load[m.group(1)] = load.get(m.group(1), 0) + 1
BLOCK = {"2026-11-04", "2026-11-13", "2026-11-25", "2026-11-26", "2026-11-27"}
d = dt.date(2026, 11, 9)
n = 0
while n < 24:
    iso = d.isoformat()
    if d.weekday() < 5 and iso not in BLOCK and load.get(iso, 0) <= 2:
        n += 1
        print(n, iso, d.strftime("%a"), "existing", load.get(iso, 0))
    d += dt.timedelta(days=1)
