import re, json, pathlib

root = pathlib.Path("C:/Users/lionelke/Downloads/JARVIS")
out = root / "runtime/overnight/2026-10-12/work-reels-scripts"


def sections(txt):
    parts = re.split(r"\n(?=## [A-Z]\d+\.)", txt)
    return [p for p in parts if re.match(r"## [A-Z]\d+\.", p)]


def table_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def grab_auctus(sec):
    sid = re.match(r"## (A\d+)", sec).group(1)
    items = []
    m = re.search(r"\*\*Post \(paste this\):\*\*\n\n(.*?)\n\n\*\*First comment", sec, re.S)
    if m:
        items.append(m.group(1))
    m = re.search(r"\*\*Message \(paste this\):\*\*\n\n(.*?)\n\n- ", sec, re.S)
    if m:
        items.append(m.group(1))
    for m in re.finditer(r"\*\*Caption \(paste\):\*\* \"(.*?)\"\n", sec):
        items.append(m.group(1))
    vo = []
    for line in sec.splitlines():
        if re.match(r"\| \d", line):
            cells = table_cells(line)
            if len(cells) >= 3:
                vo.append(cells[1])
    if vo:
        items.append(" ".join(vo))
    for m in re.finditer(r'^"(.+)"$', sec, re.M):
        items.append(m.group(1))
    return sid, items


def grab_ae(sec):
    sid = re.match(r"## (E\d+)", sec).group(1)
    items = []
    for m in re.finditer(r"\*\*Caption \(paste\):\*\* \"(.*?)\"", sec):
        items.append(m.group(1))
    txt = []
    for line in sec.splitlines():
        if re.match(r"\| \d", line):
            cells = table_cells(line)
            if len(cells) >= 2:
                t = re.sub(r"\*\*HOOK[^*]*\*\*:?\s*", "", cells[1])
                txt.append(t)
    if txt:
        items.append(" ".join(txt))
    return sid, items


for name, path, fn in [
    ("auctus", "os/auctus/content/2026-10-12-marketing-scripts.md", grab_auctus),
    ("altego", "os/altego/content/2026-10-12-reel-scripts.md", grab_ae),
]:
    txt = (root / path).read_text(encoding="utf-8")
    msgs = []
    for sec in sections(txt):
        sid, items = fn(sec)
        for i, it in enumerate(items):
            msgs.append({"to": f"{sid}.{i}", "subject": "", "body": it})
            (out / f"{name}-{sid}-{i}.txt").write_text(it, encoding="utf-8")
    (out / f"{name}-outbox.json").write_text(json.dumps({"messages": msgs}, indent=1), encoding="utf-8")
    print(name, len(msgs))
