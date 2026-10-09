# Grep areas/network/contacts/ for each ranked firm. Read-only; writes research/people-on-file.json.
# at_firm  = the contact's `firm:` or `role:` frontmatter names the firm (a person AT the firm).
# mentions = the firm name appears only in the body (alumni, a bridge, a hook) -- listed, not counted as on file.
import json, os, re, sys, glob
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
CONTACTS = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "areas", "network", "contacts"))

PAT = {  # firm -> regex (case-insensitive). Distinctive phrases only, to avoid "Element", "Loop", "Academy" noise.
 "Volant Trading": r"\bvolant\b", "GTS (Global Trading Systems)": r"\bGTS\b|global trading systems",
 "Teza Technologies": r"\bteza\b", "Vatic Labs": r"\bvatic\b", "Five Rings": r"five rings",
 "Maven Securities": r"maven securities", "XTX Markets": r"\bxtx\b", "Old Mission": r"old mission",
 "Akuna Capital": r"\bakuna\b", "Ansatz Capital": r"\bansatz\b", "Wolverine Trading": r"wolverine (trading|asset|execution)|\bwolve\.com",
 "Group One Trading": r"group one trading|\bgroup one\b", "Eagle Seven": r"eagle seven", "Headlands Technologies": r"headlands tech",
 "Radix Trading": r"radix trading|\bradix\b", "XR Trading": r"\bxr trading\b", "Hehmeyer": r"hehmeyer",
 "Simplex Trading": r"simplex trading", "Valkyrie Trading": r"valkyrie trading", "Belvedere Trading": r"belvedere trading",
 "Geneva Trading": r"geneva trading", "Gelber Group": r"\bgelber group\b|\bgelber\b", "TransMarket Group (TMG)": r"transmarket",
 "Graham Capital Management": r"graham capital", "Tudor Investment Corporation": r"tudor investment|\btudor\b",
 "Hudson Bay Capital": r"hudson bay capital", "Caxton Associates": r"\bcaxton\b", "Alphadyne Asset Management": r"alphadyne",
 "Silver Point Capital": r"silver point", "Diameter Capital Partners": r"diameter capital", "Element Capital Management": r"element capital",
 "Kepos Capital": r"\bkepos\b", "Pharo Management": r"\bpharo\b", "Crabel Capital Management": r"\bcrabel\b",
 "Rokos Capital Management": r"\brokos\b", "Bracebridge Capital": r"bracebridge", "Sculptor Capital": r"\bsculptor\b",
 "Brigade Capital Management": r"brigade capital", "Ellington Management Group": r"ellington management|\bellington\b",
 "Kirkoswald": r"kirkoswald", "Garda Capital Partners": r"\bgarda\b",
 "Engelhart Commodities Trading Partners": r"engelhart|trailstone", "Paragon Global Markets": r"paragon global",
 "Gerald Group (Gerald Metals)": r"gerald (group|metals)", "Traxys North America": r"\btraxys\b", "Concord Resources": r"concord resources",
 "Twin Eagle Resource Management": r"twin eagle", "R. Seelaus & Co.": r"seelaus", "Academy Securities": r"academy securities",
 "Odeon Capital Group": r"\bodeon\b", "Seaport Global": r"seaport (global|research)", "Brean Capital": r"\bbrean\b",
 "CastleOak Securities": r"castle ?oak", "Drexel Hamilton": r"drexel hamilton", "Brownstone Investment Group": r"brownstone investment|\bbrownstone\b",
 "JonesTrading": r"jones ?trading", "Needham & Company": r"\bneedham\b", "Penserra Securities": r"\bpenserra\b",
 "Rosenblatt Securities": r"\brosenblatt\b", "Siebert Williams Shank": r"siebert", "Loop Capital Markets": r"loop capital",
 "Mischler Financial Group": r"\bmischler\b", "Samuel A. Ramirez & Co.": r"ramirez ?& ?co|samuel a\.? ramirez", "Maxim Group": r"maxim group",
 "Wolfe Research": r"wolfe research", "Engineers Gate": r"engineers gate", "PDT Partners": r"pdt partners|\bPDT\b",
 "Quantbot": r"\bquantbot\b", "Voleon": r"\bvoleon\b", "Numerai": r"\bnumerai\b", "Rebellion Research": r"rebellion research",
 "Graviton Research Capital": r"\bgraviton\b", "Qraft Technologies": r"\bqraft\b", "GSR": r"\bGSR\b", "Wintermute": r"wintermute",
 "Keyrock": r"\bkeyrock\b", "Flowdesk": r"\bflowdesk\b", "B2C2": r"\bb2c2\b", "Kalshi": r"\bkalshi\b", "Polymarket": r"polymarket",
 "Aquatic Capital Management": r"aquatic capital|\baquatic\b",
}
CASE_SENSITIVE = {"GTS (Global Trading Systems)", "GSR", "PDT Partners"}

def front(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            if _ and not line.startswith(" "): out[k.strip()] = v.strip().strip('"')
    return out

def main():
    files = sorted(glob.glob(os.path.join(CONTACTS, "*.md")))
    docs = []
    for f in files:
        t = open(f, encoding="utf-8", errors="replace").read()
        docs.append((os.path.basename(f), front(t), t))
    res = {}
    for firm, pat in PAT.items():
        rx = re.compile(pat) if firm in CASE_SENSITIVE else re.compile(pat, re.I)
        at, men = [], []
        for name, fm, t in docs:
            head = " ".join([fm.get("firm", ""), fm.get("role", "")])
            if rx.search(head):
                at.append({"file": name, "name": fm.get("name", ""), "role": fm.get("role", ""), "tier": fm.get("tier", ""),
                           "status": fm.get("status", ""), "run": fm.get("run", ""), "hook_strength": fm.get("hook_strength", "")})
            elif rx.search(t):
                men.append(name)
        res[firm] = {"at_firm": at, "mentions": men}
    json.dump(res, open(os.path.join(HERE, "people-on-file.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    n_at = sum(1 for v in res.values() if v["at_firm"])
    print("contacts scanned:", len(docs), "| firms with someone on file:", n_at)
    for k, v in res.items():
        if v["at_firm"] or v["mentions"]:
            print("%-40s at=%d %s | mentions=%d %s" % (k, len(v["at_firm"]), [a["file"][:-3] for a in v["at_firm"]], len(v["mentions"]), [m[:-3] for m in v["mentions"]][:6]))

if __name__ == "__main__":
    main()
