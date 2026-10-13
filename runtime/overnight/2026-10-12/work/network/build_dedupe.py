import os, re, json, glob

J = "C:/Users/lionelke/Downloads/JARVIS"
W = J + "/runtime/overnight/2026-10-12/work/network"
NL = chr(10)
names = set()
firms = {}
emails = set()

for f in glob.glob(J + "/areas/network/contacts/*.md"):
    try:
        t = open(f, encoding="utf-8", errors="ignore").read(5000)
    except Exception:
        continue
    n = re.search(r"^name:\s*(.+)$", t, re.M)
    fi = re.search(r"^firm:\s*(.+)$", t, re.M)
    if n:
        names.add(n.group(1).strip().strip('"'))
    if fi:
        k = fi.group(1).strip().strip('"')
        if k:
            firms.setdefault(k, []).append(os.path.basename(f))
    for m in re.finditer(r"[\w.+-]+@[\w-]+\.[\w.-]+", t):
        emails.add(m.group(0).lower())

for f in glob.glob(J + "/areas/network/outbox/*.json") + glob.glob(J + "/areas/network/outbox/*.jsonl"):
    try:
        t = open(f, encoding="utf-8", errors="ignore").read()
    except Exception:
        continue
    for m in re.finditer(r'"(?:name|to_name|contact_name|contact)"\s*:\s*"([^"]+)"', t):
        names.add(m.group(1))
    for m in re.finditer(r'"(?:firm|company|org)"\s*:\s*"([^"]+)"', t):
        firms.setdefault(m.group(1), []).append("outbox:" + os.path.basename(f))
    for m in re.finditer(r"[\w.+-]+@[\w-]+\.[\w.-]+", t):
        emails.add(m.group(0).lower())

for f in [J + "/areas/network/alumni/pipeline.md", J + "/areas/network/alumni/unverified.md"]:
    t = open(f, encoding="utf-8", errors="ignore").read()
    for m in re.finditer(r"^\|\s*\**([A-Z][\w.'-]+(?: [A-Z][\w.'-]+){1,3})", t, re.M):
        names.add(m.group(1))

json.dump({"names": sorted(names), "firms": {k: sorted(set(v))[:5] for k, v in sorted(firms.items())}},
          open(W + "/dedupe.json", "w", encoding="utf-8"), indent=0)
open(W + "/dedupe-names.txt", "w", encoding="utf-8").write(NL.join(sorted(names)))
open(W + "/dedupe-firms.txt", "w", encoding="utf-8").write(NL.join(sorted(firms)))
open(W + "/dedupe-emails.txt", "w", encoding="utf-8").write(NL.join(sorted(emails)))
print(len(names), len(firms), len(emails))
