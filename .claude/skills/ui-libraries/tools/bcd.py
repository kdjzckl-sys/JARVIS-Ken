"""Engine-version lookup against MDN browser-compat-data (BCD).

Every platform claim in this skill ("<dialog> is iOS 15.4") should be checkable in
one command. This prints the first full, unflagged, unprefixed version for iOS
Safari, Safari, Chrome, Android WebView and Firefox, plus the Alt. Ego verdict
against its iOS floor.

    python .claude/skills/ui-libraries/tools/bcd.py api.HTMLDialogElement.showModal css.properties.anchor-name
    python .claude/skills/ui-libraries/tools/bcd.py --floor 15.4 css.selectors.has
    python .claude/skills/ui-libraries/tools/bcd.py --refresh ...   # re-download (quarterly re-verify)
    python .claude/skills/ui-libraries/tools/bcd.py --search popover # find BCD paths

Data: the resolved data.json from unpkg (@mdn/browser-compat-data), cached under
%LOCALAPPDATA%/jarvis-tools/bcd/. The raw GitHub source files list iOS and WebView
as "mirror"; the resolved package has the real numbers.
"""
import json, os, sys, urllib.request

CACHE = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "jarvis-tools", "bcd", "data.json")
URL = "https://unpkg.com/@mdn/browser-compat-data/data.json"
BROWSERS = ("safari_ios", "safari", "chrome", "webview_android", "firefox")


def load(refresh):
    if refresh or not os.path.exists(CACHE):
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with urllib.request.urlopen(URL, timeout=120) as r, open(CACHE, "wb") as f:
            f.write(r.read())
    with open(CACHE, encoding="utf-8") as f:
        return json.load(f)


def version(stmt):
    if not stmt:
        return None
    stmts = stmt if isinstance(stmt, list) else [stmt]
    for s in stmts:
        if not (s.get("flags") or s.get("prefix") or s.get("alternative_name") or s.get("partial_implementation")):
            return s.get("version_added")
    return "partial:" + str(stmts[0].get("version_added"))


def vtuple(v):
    try:
        return tuple(int(x) for x in str(v).lstrip("≤").split("."))
    except ValueError:
        return None


def verdict(ios, floor):
    if ios in (None, False) or str(ios).startswith(("preview", "partial")):
        return "not in iOS: always needs a fallback"
    t = vtuple(ios)
    if t is None:
        return f"iOS {ios}: check manually"
    return "ships as-is" if t <= vtuple(floor) else f"needs fallback below iOS {ios}"


def walk(node, path, needle, out):
    for k, v in node.items():
        if k == "__compat" or not isinstance(v, dict):
            continue
        p = f"{path}.{k}" if path else k
        if needle in k.lower():
            out.append(p)
        walk(v, p, needle, out)


def main(argv):
    floor, refresh, search = "15.0", False, None
    paths = []
    it = iter(argv)
    for a in it:
        if a == "--floor":
            floor = next(it)
        elif a == "--refresh":
            refresh = True
        elif a == "--search":
            search = next(it).lower()
        else:
            paths.append(a)
    d = load(refresh)
    print(f"BCD {d['__meta']['version']} ({d['__meta']['timestamp'][:10]}) - Alt. Ego iOS floor {floor}")
    if search:
        out = []
        walk(d, "", search, out)
        print("\n".join(out[:60]) or "no paths")
        return 0
    for p in paths:
        node = d
        try:
            for k in p.split("."):
                node = node[k]
            sup = node["__compat"]["support"]
        except (KeyError, TypeError):
            print(f"{p}: NOT FOUND (try --search)")
            continue
        row = {b: version(sup.get(b)) for b in BROWSERS}
        print(f"{p}\n    " + "  ".join(f"{b}={row[b]}" for b in BROWSERS) + f"\n    Alt. Ego: {verdict(row['safari_ios'], floor)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
