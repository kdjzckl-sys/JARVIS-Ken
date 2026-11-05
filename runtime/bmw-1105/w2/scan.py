import re, sys
for c in sys.argv[1:]:
    t = open(f"C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1105/w2/{c}.txt", errors="ignore").read()
    print("==", c, len(t))
    i = t.find("Item 1")
    k = t.find("F. (1) Your principal office")
    if k < 0:
        k = t.find("principal office and place of business")
    print(t[k:k+700])
    j = t.find("Schedule A")
    seg = t[j:j+6000] if j >= 0 else ""
    for m in re.finditer(r"(CHIEF [A-Z ]+OFFICER|MANAGING [A-Z]+|PARTNER|Chief [A-Za-z ]+Officer|Managing [A-Za-z]+)", t[j:j+40000]):
        s = max(0, m.start()-60)
        print("  >>", t[j:][s:m.end()+30].replace(chr(10), " "))
        break
    print("  SCHED A:", seg[:1800].replace(chr(10), " "))
