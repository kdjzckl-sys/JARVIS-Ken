"""Fill the real Tally form ids (and optionally the hub URL) into this kit's own files.
Class C. Writes only inside os/forge/distribution/founder-launch/. Re-runnable: it replaces the
placeholders the first time and the previously stored values after that (kept in capture/forms.json).

  py -I .../capture/set_form_ids.py <MUSTER_ID> <WARRANT_ID> [--hub https://name.netlify.app/]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
STORE = os.path.join(HERE, "forms.json")
ID = re.compile(r"^[A-Za-z0-9]{3,16}$")

args = sys.argv[1:]
hub = None
if "--hub" in args:
    i = args.index("--hub")
    hub = args[i + 1].rstrip("/") + "/"
    del args[i:i + 2]
    if not re.match(r"^https://[A-Za-z0-9.-]+\.[A-Za-z]{2,}/$", hub):
        sys.exit("hub must look like https://name.netlify.app/")
if len(args) != 2 or not all(ID.match(a) for a in args):
    sys.exit(__doc__)
new = {"MUSTER": args[0], "WARRANT": args[1], "HUB": hub}
old = json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else {}

pairs = [("MUSTER_FORM_ID", new["MUSTER"]), ("WARRANT_FORM_ID", new["WARRANT"])]
if old.get("MUSTER"):
    pairs.append(("tally.so/r/%s?" % old["MUSTER"], "tally.so/r/%s?" % new["MUSTER"]))
if old.get("WARRANT"):
    pairs.append(("tally.so/r/%s?" % old["WARRANT"], "tally.so/r/%s?" % new["WARRANT"]))
if hub:
    pairs.append(("https://HUB_URL/", hub))
    if old.get("HUB"):
        pairs.append((old["HUB"], hub))
elif old.get("HUB"):
    new["HUB"] = old["HUB"]

changed = 0
for root, _, files in os.walk(KIT):
    for fn in files:
        if not fn.endswith((".md", ".html")):
            continue
        p = os.path.join(root, fn)
        t = open(p, encoding="utf-8").read()
        u = t
        for a, b in pairs:
            if a != b:
                u = u.replace(a, b)
        if u != t:
            open(p, "w", encoding="utf-8", newline="").write(u)
            changed += 1
            print("updated", os.path.relpath(p, KIT))
json.dump(new, open(STORE, "w", encoding="utf-8"), indent=1)
print("%d files updated; ids stored in %s" % (changed, STORE))
