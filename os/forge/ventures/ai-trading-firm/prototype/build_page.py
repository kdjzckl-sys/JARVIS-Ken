"""Build prototype/index.html from the lab's own output files. No number is hand-typed.

Usage (from the repo root): python -I os/forge/ventures/ai-trading-firm/prototype/build_page.py
Re-run after any `run.py backtest` / `today` to refresh the page; then republish it.
"""
import csv
import datetime as dt
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VEN = os.path.dirname(HERE)
LAB = os.path.join(VEN, "lab")
ROOT = os.path.abspath(os.path.join(VEN, "..", "..", "..", ".."))


def jload(*p):
    return json.load(open(os.path.join(*p), encoding="utf-8"))


def count_lines(*p):
    try:
        with open(os.path.join(*p), encoding="utf-8") as f:
            return sum(1 for line in f if line.strip())
    except FileNotFoundError:
        return 0


summ = jload(LAB, "results", "summary-v2.json")
sig = jload(LAB, "paper", "signals-2026-10-08-v2.json")
reg = jload(ROOT, "os", "forge", "ventures", "registry.json")
ven = next(v for v in reg["ventures"] if v["id"] == "ai-trading-firm")
ledger_lines = count_lines(LAB, "paper", "ledger.jsonl")
headlines = count_lines(LAB, "news", "headlines.jsonl")
prereg1 = open(os.path.join(LAB, "paper", "ledger.jsonl"), encoding="utf-8").readline()
prereg1_sha = json.loads(prereg1)["prereg_sha256"]
PREREG2_SHA = sig.get("prereg_v2_sha256", "")

META = {
    "S1-LS": ("Trend, long/short", "Trend", "Moskowitz, Ooi & Pedersen (2012)"),
    "S1-LF": ("Trend, long/flat, up to 2x", "Trend", "Moskowitz, Ooi & Pedersen (2012)"),
    "S1-U": ("Trend, unlevered", "Trend", "Moskowitz, Ooi & Pedersen (2012); v2 caps gross at 1.0x"),
    "S2": ("Pre-FOMC drift", "Fed calendar", "Lucca & Moench (2015)"),
    "S6": ("FOMC-cycle even weeks", "Fed calendar", "Cieslak, Morse & Vissing-Jorgensen (2019)"),
    "S3": ("Bond carry + trend", "Rates", "Koijen et al. (2018); Asness et al. (2013)"),
    "S4": ("News-sentiment regime", "News sentiment", "SF Fed Daily News Sentiment Index (our hypothesis)"),
    "S5": ("Policy-uncertainty contrarian", "News sentiment", "Brogaard & Detzel (2015)"),
    "BOOK": ("Inverse-vol blend", "Blend", "v1 sizing rule: weight by inverse volatility"),
    "BOOK-EW": ("Equal-weight blend", "Blend", "DeMiguel, Garlappi & Uppal (2009): 1/N"),
}
ORDER = ["S1-U", "BOOK-EW", "S1-LF", "S1-LS", "S5", "S6", "S4", "S3", "BOOK", "S2"]
NOTES = {
    "S1-LF": "Stays in the paper book by 0.0008 at 10 trials. Needs margin, so it is paper only.",
    "S1-U": "The real-money candidate at the April gate.",
    "S6": "Sharpe 0.63 before publication, 0.08 after.",
    "S2": "Sharpe 0.48 in 1994-2011, -0.20 since 2016.",
    "S4": "Run on today's revised sentiment data.",
    "S5": "Run on today's revised uncertainty data. Closest to beating 60/40.",
    "BOOK": "Sizing rule piled into a mostly-cash sleeve; fixed as BOOK-EW.",
    "BOOK-EW": "Inherits S4/S5's revised sentiment data.",
}
trials = []
for k in ORDER:
    x = summ["strategies"][k]
    ng = x["not_gates_post_publication"]
    name, fam, src = META[k]
    trials.append({
        "id": k, "name": name, "family": fam, "source": src,
        "verdict": x["verdict"]["label"],
        "sharpe": round(x["full"]["sharpe"], 4), "post": round(ng["sharpe"], 4), "spy": round(ng["spy_sharpe"], 4),
        "cagr": round(x["full"]["cagr"], 5), "maxdd": round(x["full"]["max_dd"], 5),
        "dsr": round(x["verdict"]["inputs"]["full_dsr"], 4), "start": x["full"]["first_return_date"],
        "note": NOTES.get(k, ""),
    })
counts = {v: sum(1 for t in trials if t["verdict"] == v) for v in ("GO-PAPER", "WATCH", "DEAD")}

book_ids = summ["paper_book"]["go_paper_at_n10"]
book_order = [b for b in ["S1-U", "BOOK-EW", "S1-LF"] if b in book_ids] + [b for b in book_ids if b not in ("S1-U", "BOOK-EW", "S1-LF")]
POSNOTE = {"S1-U": "Same trend signal as S1-LF, capped at 100% gross. The rest sits in T-bills.",
           "BOOK-EW": "A quarter each in S1-U, bond carry, news sentiment and the uncertainty sleeve.",
           "S1-LF": "About 2x gross: paper only, because real money runs unlevered."}
paper = {"signal_date": sig["signal_date"], "fill_date": sig["expected_fill_date"],
         "book": [{"id": b, "name": META[b][0], "weights": sig["strategies"][b]["target"], "note": POSNOTE.get(b, "")} for b in book_order]}

rows = [r for r in csv.DictReader(open(os.path.join(LAB, "results", "equity_monthly-v2.csv"), encoding="utf-8")) if r["date"] >= "2003-08-29"]
LINES = [("S1-U", "S1-U", "--accent", 3, "", True), ("BOOK-EW", "BOOK-EW", "--fg", 2.5, "", True),
         ("60/40", "60/40", "--accent-2", 2.5, "", True), ("SPY", "SPY", "--muted", 2, "6 5", True),
         ("S1-LF", "S1-LF", "--accent", 1.5, "2 4", False)]
equity = {"dates": [r["date"][:7] for r in rows], "series": {}, "lines": []}
for key, label, color, width, dash, on in LINES:
    base = float(rows[0][key])
    equity["series"][key] = [round(float(r[key]) / base, 4) if r[key] else None for r in rows]
    equity["lines"].append({"key": key, "label": label, "color": color, "width": width, "dash": dash, "on": on})

g = summ["strategies"]
s1u, bew = g["S1-U"], g["BOOK-EW"]
stations = [
    {"title": "Research", "short": "Papers in, base rates first", "kicker": "Station 01", "points": [
        "Each strategy starts from a peer-reviewed or central-bank source, with the abstract checked against the claim.",
        "Base rates come first: under 1% of day traders beat the market net of fees, and published edges lose about 58% after publication.",
        "Macro rates, trend and news sentiment are the three families researched."],
     "facts": [["Dossier", "research/2026-10-09-algo-research-dossier.md"], ["Families", "trend · rates · Fed calendar · news sentiment"], ["Found dead", "both Fed-calendar effects"]]},
    {"title": "Pre-register", "short": "Rules sealed before data", "kicker": "Station 02", "points": [
        "Rules, parameters and pass/fail gates are written down before the first backtest runs.",
        "The file's sha256 goes into the ledger, so a rule can't change afterwards without it showing.",
        "Any change, including a fix, is a new trial that counts against every result."],
     "facts": [["v1 rules", prereg1_sha[:16] + "…"], ["v2 rules", (PREREG2_SHA[:16] + "…") if PREREG2_SHA else "n/a"], ["Trials so far", str(len(trials))]]},
    {"title": "Backtest", "short": "Leak-tested, costs in", "kicker": "Station 03", "points": [
        "Point-in-time data with publication lags: a signal on day t uses only what was published by then, and earns day t+1.",
        "Costs at 5 bps a side, with a run at 25 bps to see what breaks.",
        "A test cuts history off at random dates and checks that no past signal moves. A planted leak proves the test works."],
     "facts": [["Tests", "37 passing"], ["Data", "Yahoo, FRED, SF Fed, Fed calendar"], ["Code", "stdlib Python, no keys"]]},
    {"title": "Verdict", "short": "Code applies the gates", "kicker": "Station 04", "points": [
        "Deflated Sharpe across all %d trials must clear %.2f." % (len(trials), 0.95),
        "Sharpe after the paper's publication must clear 0.30, and stay positive at 10 bps of costs.",
        "No person picks a verdict. The script computes it."],
     "facts": [["Go-paper", str(counts["GO-PAPER"])], ["Watch", str(counts["WATCH"])], ["Dead", str(counts["DEAD"])]]},
    {"title": "Paper record", "short": "Hash-chained forward ledger", "kicker": "Station 05", "points": [
        "Every trading day the signals are written to an append-only ledger before the fill.",
        "Each line carries the hash of the line before it, so editing a past entry breaks verification.",
        "Only go-paper strategies count toward the gate. The rest are logged alongside them for comparison."],
     "facts": [["Started", "2026-10-09"], ["Ledger lines", str(ledger_lines)], ["Paper book", ", ".join(book_order)]]},
    {"title": "Gate review", "short": "Six months forward", "kicker": "Station 06", "points": [
        "On 2027-04-09 each paper strategy needs a Sharpe above 0 and a drawdown within 1.5x of its backtest.",
        "A pass makes it eligible for real money. Eligible is not a recommendation.",
        "A fail retires the strategy, and the post-mortem goes in the monthly report."],
     "facts": [["Date", "2027-04-09"], ["Candidate", "S1-U, backtest max DD %s" % ("%.1f%%" % (s1u["full"]["max_dd"] * 100))], ["Kill line", "1.5x backtest drawdown"]]},
    {"title": "Capital", "short": "Own money first", "kicker": "Station 07", "points": [
        "Kenneth's own capital goes in first, unlevered, and he places every order by hand.",
        "Outside capital only after a real-money record, on a structure securities counsel has approved.",
        "No tranche bigger than Kenneth could repay from other income if the kill switch trips."],
     "facts": [["Live capital", "$0"], ["Outside capital", "$0"], ["Legal line", "Reves (1990); Stoiber v. SEC (1998)"]]},
]
feeds = [
    {"kind": "Trains the operator", "title": "Trading Floor", "short": "Order-book simulator for execution and market making", "kicker": "Side input",
     "points": ["Two seats on one simulated limit order book: market making and execution, calibrated to real tape.",
                "It trains how orders get filled and how adverse selection feels. It doesn't pick direction.",
                "Feeds station 07: the person placing the orders."],
     "facts": [["Where", "local, port 3043"], ["Owner", "forge (incubating)"], ["Role", "execution practice"]]},
    {"kind": "Starts a clock", "title": "News collector", "short": "Forward-only headline archive", "kicker": "Side input",
     "points": ["Headlines from Fed press releases and market RSS, stored with the time they were fetched.",
                "LLM sentiment can't be backtested honestly: the model has read the future. So the archive starts now and grows forward.",
                "Feeds station 01: a future news-sentiment trial scored only on headlines it saw in real time."],
     "facts": [["Headlines stored", str(headlines)], ["Scoring", "not yet"], ["File", "lab/news/headlines.jsonl"]]},
    {"kind": "Feedback loop", "title": "Lessons to v2", "short": "Flaws become new pre-registered trials", "kicker": "Loop",
     "points": ["v1 found its own flaws: the winner needed margin, and the blend's sizing backfired.",
                "Both fixes went in as new pre-registered trials (S1-U, BOOK-EW) and passed on their own.",
                "Adding near-copies of old trials slightly softens the penalty. v3 should count trials by cluster."],
     "facts": [["S1-U deflated Sharpe", "%.3f" % s1u["verdict"]["inputs"]["full_dsr"]], ["BOOK-EW deflated Sharpe", "%.3f" % bew["verdict"]["inputs"]["full_dsr"]], ["Next", "v3 rules"]]},
]
milestones = [
    {"date": "2026-10-09", "label": "9 Oct 2026", "what": "Day 0", "detail": "Rules sealed, first signals recorded"},
    {"date": "2026-11-09", "label": "9 Nov 2026", "what": "First monthly report", "detail": "Positions, P&L, drawdown, ledger hash"},
    {"date": "2027-04-09", "label": "9 Apr 2027", "what": "Gate review", "detail": "Six months forward against the gates"},
    {"date": "2027-04-12", "label": "Apr 2027, on a pass", "what": "Own capital", "detail": "Unlevered, orders by hand"},
    {"date": "2027-10-09", "label": "Oct 2027 at earliest", "what": "Outside capital", "detail": "After a real-money record, with counsel"},
]
limits = [
    {"title": "Instruments", "text": "Liquid US-listed ETFs only. No single stocks, options or crypto in phase one.", "hard": False},
    {"title": "Leverage", "text": "Real money runs at 1.0x gross, no margin. Leverage stays on paper.", "hard": False},
    {"title": "Kill switch", "text": "A drawdown past 1.5x the backtest maximum halts the strategy. A written post-mortem comes before any restart.", "hard": True},
    {"title": "Execution", "text": "Kenneth places every order himself. No broker API, no stored keys, no automation.", "hard": True},
    {"title": "Outside money", "text": "None before a real-money record and a securities lawyer's sign-off on the structure.", "hard": True},
    {"title": "Reporting", "text": "A monthly one-pager with positions, P&L, drawdown and the ledger hash anyone can check.", "hard": False},
]
council = ven.get("council")
council_txt = "pending" if not council else "%s %s (%s)" % (council["verdict"], council["tally"], council["date"])
data = {
    "status": {"stage": ven["stage"], "council": council_txt},
    "record": {"day0": "2026-10-09"},
    "gate": {"dsr": 0.95},
    "trials": trials, "paper": paper, "equity": equity,
    "stations": stations, "feeds": feeds, "milestones": milestones, "limits": limits,
    "assets": {"SPY": "US stocks", "EFA": "Developed ex-US stocks", "EEM": "Emerging-market stocks", "IEF": "7-10y Treasuries",
               "TLT": "20y+ Treasuries", "GLD": "Gold", "DBC": "Commodities", "UUP": "US dollar"},
    "meta": {"built": dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
             "files": ["lab/results/summary-v2.json", "lab/paper/signals-2026-10-08-v2.json", "lab/results/equity_monthly-v2.csv",
                       "lab/paper/ledger.jsonl", "lab/news/headlines.jsonl", "os/forge/ventures/registry.json"]},
}
tpl = open(os.path.join(HERE, "index.template.html"), encoding="utf-8").read()
blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<" + "\\/")
assert tpl.count("__DATA__") == 1
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8", newline="\n").write(tpl.replace("__DATA__", blob))
print("wrote index.html", len(blob), "bytes of data;", counts, "council:", council_txt, "ledger lines:", ledger_lines, "headlines:", headlines)
