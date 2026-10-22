# Fill the Lead and Ranked table sections of ../firms.md from firms-ranked.json + people-on-file.json.
# Re-runnable: replaces whatever sits between the section heading and the next '## ' heading.
import json, os, re, sys
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "firms.md")
firms = json.load(open(os.path.join(HERE, "firms-ranked.json"), encoding="utf-8"))
people = json.load(open(os.path.join(HERE, "people-on-file.json"), encoding="utf-8"))

DESK = {"cash_eq": "cash eq", "eq_deriv": "options", "delta_one": "ETF/delta one", "rates": "rates", "commod": "commodities",
        "credit": "credit", "fx": "FX", "macro": "macro", "systematic": "systematic", "crypto": "crypto",
        "pred": "prediction mkts", "other": "other", "unknown": "not itemized"}
BSHORT = {"a": "prop", "b": "HF", "c": "commod", "d": "BD", "e": "AI", "f": "FI AM", "g": "FI adv/IDB"}
HC = {  # display overrides for headcounts the source states as a range or phrase
    "Wolverine Trading": "342-390", "Group One Trading": "over 100", "Headlands Technologies": "over 150",
    "Radix Trading": "under 150", "Gelber Group": "over 200", "R. Seelaus & Co.": "60+", "Odeon Capital Group": "100+ (S&T/research only)",
    "Seaport Global": "200+ (S&T only)", "CastleOak Securities": "~75", "Siebert Williams Shank": "135+", "Keyrock": "220+",
    "Flowdesk": "200+", "Pharo Management": "48 US entity; 140 firm-wide (own posting)", "Caxton Associates": "155 (130 LLP + 25 US)",
    "Kirkoswald": "52 (42 NY + 10 UK)", "Vatic Labs": "40 (2024, inactive reg.)", "Old Mission": "263 (ADV AM arm: 140)",
    "Maven Securities": "386 (2023 figure)", "PDT Partners": "285 (site: ~250)", "Needham & Company": "195 excl. clerical",
    "Loop Capital Markets": "250 excl. clerical", "Wintermute": "140", "Gerald Group (Gerald Metals)": "227",
}

def esc(s): return str(s).replace("|", "/").replace("\n", " ")

def headcount(f):
    hc = HC.get(f["firm"])
    raw = str(f.get("headcount"))
    if hc is None:
        m = re.search(r"firmSize=(Small|Medium|Large)", raw)
        if m: hc = "? (FINRA %s: %s reg. persons)" % (m.group(1), {"Small": "1-150", "Medium": "151-499", "Large": "500+"}[m.group(1)])
        elif f["conf_norm"] == "unsourced": hc = "?"
        else: hc = raw
    url, conf = f.get("headcount_source_url"), f["conf_norm"]
    if conf == "unsourced" and "FINRA" in hc:
        conf = "unsourced (proxy)"
    if not url: return "%s · %s" % (esc(hc), conf)
    urls = [u.strip() for u in url.split(";") if u.strip()]
    links = "[%s](%s)" % (conf, urls[0]) + "".join(" [+%d](%s)" % (i, u) for i, u in enumerate(urls[1:], 2))
    return "%s · %s" % (esc(hc), links)

def careers(f):
    c = str(f.get("careers_url") or "")
    m = re.search(r"https?://[^\s;)'\"]+", c)
    if re.match(r"(?i)\s*(none|unreachable)", c):
        return "none" + (" ([site](%s))" % m.group(0) if m else "")
    return "[careers](%s)" % m.group(0) if m else "none"

def ppl(f):
    p = people.get(f["firm"], {"at_firm": [], "mentions": []})
    at = ["`%s`%s" % (a["file"][:-3], "" if a["tier"] in ("md", "") else " (%s)" % a["tier"]) for a in p["at_firm"]]
    men = [m[:-3] for m in p["mentions"]]
    if at:
        return ", ".join(at) + (" (+%d mention%s)" % (len(men), "" if len(men) == 1 else "s") if men else "")
    if men:
        return "none at firm; mentioned in " + ", ".join("`%s`" % m for m in men[:3]) + (" +%d" % (len(men) - 3) if len(men) > 3 else "")
    return "none"

def lead():
    n = len(firms)
    tiers = Counter(f["tier_norm"] for f in firms)
    bk = Counter(f["bucket"] for f in firms)
    cross = {b: Counter(f["tier_norm"] for f in firms if f["bucket"] == b) for b in "abcde"}
    def tb(b): return "%s A / %s B / %s ?" % (cross[b]["A"], cross[b]["B"], cross[b]["?"])
    ly = [f for f in firms if f["r"] == "live_yes"]
    lu = [f for f in firms if f["r"] == "live_unclear"]
    py = [f for f in firms if f["r"] == "prog_yes"]
    np_ = [f for f in firms if f["r"] == "none_program"]
    np_local = [f for f in np_ if f["p"] in ("nyc", "nj", "ct", "ny_office")]
    np_dm = [f for f in np_ if people.get(f["firm"], {}).get("at_firm")]
    np_md = [f for f in np_dm if any(a["tier"] == "md" for a in people[f["firm"]]["at_firm"])]
    on_file = sum(1 for f in firms if people.get(f["firm"], {}).get("at_firm"))
    def names(fs): return ", ".join("%s (%s)" % (f["firm"].split(" (")[0], {"nyc": "NYC", "nj": "NJ", "ct": "CT", "ny_office": "NY area", "chicago": "Chicago", "us_other": "Boston" if "Bracebridge" in f["firm"] else "US", "non_us": "HK" if "Engineers" in f["firm"] else "non-US"}[f["p"]]) for f in fs)
    L = []
    L.append("1. **%d firms ranked: %d Tier A (<200), %d Tier B (200-500), %d unsized (`?`).** They come from 96 research records, which deduped to 92. I dropped 9 over 500 and removed 3 (one defunct, one absorbed, one unidentified), and rebuilt Garda from its role files. Unsized firms stay in the table but are flagged; most are small broker-dealers that FINRA puts at 1-150 or 151-499 registered persons." % (n, tiers["A"], tiers["B"], tiers["?"]))
    L.append("2. **By bucket:** prop/market makers %d (%s) · hedge funds %d (%s) · commodity merchants %d (%s) · boutique broker-dealers %d (%s) · AI/ML trading %d (%s)." % (
        bk["a"], tb("a"), bk["b"], tb("b"), bk["c"], tb("c"), bk["d"], tb("d"), bk["e"], tb("e")))
    L.append("3. **%d firms have a live Summer 2027 posting he's eligible for as written:** %s. %d more are live but silent or conditional on class year: %s. Two live **sophomore weeks** (not summers) are also open to him: %s. Every other live seat is gated to the class of 2028 (apply-anyway lane only), PhD-only or pure SWE (PDT, Voleon), or outside the US with no year stated (Flowdesk Paris)." % (
        len(ly), names(ly), len(lu), names(lu), names(py)))
    L.append("4. **%d firms are no-program decision-maker doors:** no formal program, and nothing on the record excludes a sophomore. %d of them sit in NY/NJ/CT. %d already have someone on file in `areas/network/contacts/`, %d of those at founder/MD level. Across the whole table, %d of %d firms have someone on file." % (
        len(np_), len(np_local), len(np_dm), len(np_md), on_file, n))
    L.append("5. **Deadline inside 14 days:** Bracebridge's 2027 Sophomore Winternship **closes 2026-10-16 at 12PM ET, 7 days out** (`roles/bracebridge-capital-sophomore-winternship-2027.md`, packet drafted). Nothing else in this universe states a close date that soon. Geneva's is 2026-12-23 (expected), and that seat is class-of-2028 only.")
    return "\n".join(L)

def table():
    rows = ["| # | Score | Firm | Tier | Headcount · source | Desks | Location | S2027 status | Eligible (May 2029 grad) | Careers | People on file |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, f in enumerate(firms, 1):
        rows.append("| %d | %d `%s` | **%s** · %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            i, f["score"], f["r"], esc(f["firm"]), BSHORT[f["bucket"]], f["tier_norm"], headcount(f),
            ", ".join(DESK[x] for x in f["d"]), esc(f["loc"]), esc(f["s27"]), esc(f["elig"]), careers(f), ppl(f)))
    return "\n".join(rows)

NOTES = """
**How to read the table, and what the score can't see:**
- **Maxim (#3) ranks on paper, not on fit.** It's a rotational program across Capital Markets, IB, Research and Wealth Management, not an S&T seat. Seniors get priority, and "rising juniors may be considered." Applications run through December. Headcount is unverified (FINRA Medium, 151-499 registered persons).
- **Garda (#4) is the strongest pure trading seat in the table.** It has NY Rates and Credit trading-analyst intern seats, and no class year is stated. Both packets are drafted, and two Garda decision-makers are on file (`tim-magnusson`, CIO; `gary-cameron`, Deputy CIO and head of NY). It scores `live_unclear`, not `live_yes`, only because the posting is silent on year, and juniors will be in that pool.
- **Five Rings (#28) is held down by `not itemized` desks**, not by reachability. LINK is a live sophomore week in NYC with a packet drafted.
- **Tier caveats.** Seaport is `?` because S&T alone is 200+, so the total could be near 500. Sculptor's 343 covers the adviser entity only; its parent, Rithm Capital, is far larger, and the BRIEF doesn't say whether the cap applies at parent level. Maven's 386 is a 2023 figure.
- **Not trading firms in the usual sense, kept because their records don't exclude them:** Rebellion Research (a 4-person RIA and conference business), Paragon (agency futures brokerage, "does not participate in proprietary trading"), and Polymarket (an exchange).
- **`out` (score 0):** PDT and Voleon. Their only live seats are PhD-only or pure SWE. Both have an NYC presence, so they're watch-for-2029-grad-roles, not doors.
"""

def replace_section(md, heading, body):
    pat = re.compile(r"(## %s\n)(.*?)(?=\n## |\Z)" % re.escape(heading), re.S)
    assert pat.search(md), heading
    return pat.sub(lambda m: m.group(1) + "\n" + body + "\n", md, count=1)

md = open(MD, encoding="utf-8").read()
md = replace_section(md, "Lead", lead())
md = replace_section(md, "Ranked table", table() + "\n" + NOTES)
md = md.replace("**Status:** SKELETON. Sections below fill in stages. If this line is still here, the fill did not finish.",
                "**Status:** complete. %d firms ranked. Re-run order: `merge.py` -> `rank.py firms-in.json firms-ranked.json` -> `people_scan.py` -> `render_md.py`." % len(firms))
open(MD, "w", encoding="utf-8").write(md)
print(lead())
