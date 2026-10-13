"""Pre-save gate for every postable piece in content.py. Class C, $0, no network.

  py -I os/forge/distribution/founder-launch/checks/gate.py          # full report, exit 1 on any failure
  py -I .../checks/gate.py --fails                                    # failures only

Checks, per piece:
  1. slop: bin/slop/score.py --stdin --json must return score 0.0 (the brief: "fix it to 0").
  2. X length: every X post <= 280 weighted characters (a URL counts 23); the X bio <= 160.
  3. banned strings: WARRANT hard stops (decision 2026-10-04 + 2026-10-13) and the MUSTER rules
     (no buy/sell calls, no award-moves-stock claim), matched on word boundaries.
  4. MUSTER pieces that name a company carry "Not investment advice."
Writes checks/gate-report.md.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)
ROOT = os.path.normpath(os.path.join(KIT, "..", "..", "..", ".."))
SCORE = os.path.join(ROOT, "bin", "slop", "score.py")
sys.path.insert(0, KIT)
import content as C  # noqa: E402

URL = re.compile(r"https?://\S+")
BANNED_W = [r"we file", r"file for you", r"files for you", r"on your behalf, we", r"\bSLA\b", r"guarantee",
            r"\bcertified\b", r"\bcompliant\b", r"\bfine[sd]?\b", r"readiness review", r"request a review",
            r"book a", r"\bon-call\b", r"within \d+ hours, we", r"send us your", r"share your SBOM",
            r"ArmorCode", r"Finite State", r"Drata", r"CVD Portal", r"Aikido", r"OneTrust"]
BANNED_M = [r"\bbuy\b", r"\bsell\b(?! into)", r"price target", r"\bupside\b", r"will (rise|rally|jump|pop)",
            r"moves? the stock", r"stock (moves|jumps|pops)", r"\balpha\b", r"\bit moves\b"]
COMPANY = re.compile(r"General Dynamics|Lockheed|Boeing|AeroVironment|Northrop|Huntington|HII|Electric Boat|"
                     r"Bath Iron|NASSCO|Palantir|SAIC|Leidos", re.I)


def xlen(s):
    return len(URL.sub("x" * 23, s))


def slop(text):
    r = subprocess.run([sys.executable, "-I", SCORE, "--stdin", "--json"], input=text, capture_output=True,
                       text=True, timeout=60, encoding="utf-8")
    j = json.loads(r.stdout)
    fired = [k for k, v in j["structural"].items() if v.get("fired")]
    fams = [k for k, v in (j.get("families") or {}).items() if isinstance(v, dict) and v.get("points")]
    return j["score"], fired, fams


pieces = []  # (id, venture, kind, text)
pieces.append(("x-bio", "BOTH", "xbio", C.X_BIO))
pieces.append(("x-pinned", "BOTH", "xthread", "\n\n".join(C.PINNED)))
for i, p in enumerate(C.PINNED, 1):
    pieces.append(("x-pinned-%d" % i, "BOTH", "xpost", p))
for d in C.DAYS:
    tag = "d%02d" % d["n"]
    posts = d["x"]["posts"]
    pieces.append((tag + "-x", d["v"], "xthread", "\n\n".join(posts)))
    for k, p in enumerate(posts, 1):
        pieces.append((tag + "-x%d" % k, d["v"], "xpost", p))
    pieces.append((tag + "-x-reply", d["v"], "xpost", d["x_reply"]))
    pieces.append((tag + "-li", d["v"], "li", d["li"]["text"]))
    pieces.append((tag + "-li-comment", d["v"], "li", d["li_comment"]))
    pieces.append((tag + "-ig", d["v"], "ig", d["ig"]["caption"]))
for r in C.REELS:
    for k in ("ig", "li", "x"):
        if r[k].startswith("(day-"):
            continue
        pieces.append(("reel-%s-%s" % (r["id"], k), r["v"], "xpost" if k == "x" else k, r[k]))
for k, v in C.FORM_COPY.items():
    pieces.append(("form-" + k, "MUSTER" if k.startswith("muster") else "WARRANT", "form", v))

fails, rows = [], []
for pid, v, kind, text in pieces:
    problems = []
    if kind == "xpost" and xlen(text) > 280:
        problems.append("X length %d > 280" % xlen(text))
    if kind == "xbio" and len(text) > 160:
        problems.append("bio length %d > 160" % len(text))
    low = text
    if v in ("WARRANT", "BOTH"):
        for b in BANNED_W:
            if re.search(b, low, re.I) and not re.search(r"never (files|ask)|WARRANT never|nobody can promise|"
                                                         r"promises to file|refused to make", low, re.I):
                problems.append("WARRANT banned: " + b)
    if v in ("MUSTER", "BOTH"):
        for b in BANNED_M:
            if re.search(b, low, re.I) and not re.search(r"never says buy or sell", low, re.I):
                problems.append("MUSTER banned: " + b)
        if v == "MUSTER" and kind in ("xpost", "xthread", "li", "ig") and COMPANY.search(text) \
                and "Not investment advice" not in text and not pid.endswith(("-reply", "-comment")) \
                and not re.search(r"-x\d$", pid):
            problems.append("names a company but has no 'Not investment advice.'")
    if "—" in text or "–" in text:
        problems.append("em/en dash")
    sc, fired, fams = (None, [], []) if kind == "xpost" and pid.startswith(("d", "x-pinned-")) and "-reply" not in pid \
        else slop(text)
    if sc is not None and sc != 0.0:
        problems.append("slop %.1f fired=%s families=%s" % (sc, fired, fams))
    rows.append((pid, kind, xlen(text) if kind.startswith("x") else len(text), sc, "; ".join(problems) or "ok"))
    if problems:
        fails.append(pid)

only = "--fails" in sys.argv
out = ["# Gate report (checks/gate.py)", "",
       "Slop = bin/slop/score.py --stdin --json, must be 0.0. X posts inside a thread are length-checked one by one "
       "and slop-scored as the whole thread. %d pieces, %d failing." % (len(pieces), len(fails)), "",
       "| Piece | Kind | Length | Slop | Result |", "|---|---|---|---|---|"]
for pid, kind, ln, sc, res in rows:
    if only and res == "ok":
        continue
    out.append("| %s | %s | %s | %s | %s |" % (pid, kind, ln, "-" if sc is None else sc, res))
open(os.path.join(HERE, "gate-report.md"), "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out[4:] if only else out[2:3]))
for pid, kind, ln, sc, res in rows:
    if res != "ok":
        print("FAIL", pid, res)
sys.exit(1 if fails else 0)
