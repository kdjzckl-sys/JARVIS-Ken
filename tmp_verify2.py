import re, html

t = open("C:/Users/lionelke/AppData/Local/Temp/e1121.xml", encoding="utf-8").read()
t = re.sub(r"<[^>]+>", "", t)
t = html.unescape(t)
t = re.sub(r"\s+", " ", t)

for term in ["motive power container", "permanently closed"]:
    i = t.find("The capacity of a")
    for m in re.finditer(r"The capacity of a[^;]*" + term + r"[^;]*;", t):
        print("SOURCE:", repr(m.group(0)))
    print("")
