import re, sys
pairs = {"170969": "468-5600|468 5600|4685600", "290245": "430-2250|430 2250|4302250", "160635": "207-5200|207 5200|2075200"}
for c, pat in pairs.items():
    t = open(f"C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1105/w2/{c}.txt", errors="ignore").read()
    print("==", c)
    for m in list(re.finditer(pat, t))[:3]:
        print("  PH:", t[max(0, m.start()-120):m.end()+20].replace(chr(10), " "))
    for m in list(re.finditer(r"(CHIEF FINANCIAL|CHIEF OPERATING|CHIEF COMPLIANCE|Chief Financial|Chief Operating|Chief Compliance|MANAGING PARTNER|MANAGING MEMBER)", t))[:6]:
        print("  OFF:", t[max(0, m.start()-120):m.end()+60].replace(chr(10), " "))
