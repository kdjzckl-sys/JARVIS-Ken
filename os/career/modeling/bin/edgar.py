"""SEC XBRL company facts -> annual history + LTM, with the two data-pull traps handled.

    $env:SEC_USER_AGENT = "First Last you@domain.com"     # SEC fair-access policy requires a contact
    py os/career/modeling/bin/edgar.py STRL                 # summary table to stdout
    py os/career/modeling/bin/edgar.py STRL --years 7 --csv strl_facts.csv
    py os/career/modeling/bin/edgar.py --json saved_companyfacts.json   # offline, no key needed

Trap 1, mis-tagged periods: a 10-Q can file a quarter under an annual fy/fp label (FIX's Q1-26
10-Q tagged one quarter as FY2025 revenue, and SEC's frames API picked it up). Every period here
is classified by its real start/end dates, never by fy, fp or frame.

Trap 2, restatements: the same period is re-reported in later filings. By default the ORIGINAL
filing's value is kept (what the market saw at the time); --latest keeps the most recent. Any
period whose value changed between filings is listed, so you decide which one the model uses.

Values: USD in $mm, EPS in $, share counts in mm. Run with `py` (the bare `python` here is 3.11).
"""
import argparse
import csv
import json
import os
import sys
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

CACHE = Path(__file__).resolve().parent.parent / ".cache"
FORMS = {"10-K", "10-Q", "10-K/A", "10-Q/A", "20-F", "20-F/A", "40-F"}

# label -> (kind, [candidate tags in priority order]); first tag with a value for a period wins.
# kind: flow (sums across periods), eps (LTM is approximate), avgshares (no LTM), instant (balance)
CONCEPTS = [
    ("Revenue", "flow", ["RevenueFromContractWithCustomerExcludingAssessedTax", "Revenues",
                         "SalesRevenueNet", "RevenueFromContractWithCustomerIncludingAssessedTax"]),
    ("Cost of revenue", "flow", ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold"]),
    ("Gross profit", "flow", ["GrossProfit"]),
    ("SG&A / G&A", "flow", ["SellingGeneralAndAdministrativeExpense", "GeneralAndAdministrativeExpense"]),
    ("Operating income", "flow", ["OperatingIncomeLoss"]),
    ("D&A", "flow", ["DepreciationDepletionAndAmortization", "DepreciationAmortizationAndAccretionNet",
                     "DepreciationAndAmortization"]),
    ("Interest expense", "flow", ["InterestExpense", "InterestExpenseNonoperating"]),
    ("Income tax", "flow", ["IncomeTaxExpenseBenefit"]),
    ("Net income to NCI", "flow", ["NetIncomeLossAttributableToNoncontrollingInterest"]),
    ("Net income (common)", "flow", ["NetIncomeLoss"]),
    ("Diluted EPS", "eps", ["EarningsPerShareDiluted"]),
    ("Diluted shares (wtd)", "avgshares", ["WeightedAverageNumberOfDilutedSharesOutstanding"]),
    ("Cash from operations", "flow", ["NetCashProvidedByUsedInOperatingActivities"]),
    ("Capex", "flow", ["PaymentsToAcquirePropertyPlantAndEquipment"]),
    ("Stock-based comp", "flow", ["ShareBasedCompensation", "AllocatedShareBasedCompensationExpense"]),
    ("Cash & equivalents", "instant", ["CashAndCashEquivalentsAtCarryingValue",
                                       "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"]),
    ("Debt, total (tagged)", "instant", ["LongTermDebt", "DebtInstrumentCarryingAmount"]),
    ("Debt, current", "instant", ["LongTermDebtCurrent", "DebtCurrent"]),
    ("Debt, noncurrent", "instant", ["LongTermDebtNoncurrent"]),
    ("Finance lease liability", "instant", ["FinanceLeaseLiability"]),
    ("Contract liabilities", "instant", ["ContractWithCustomerLiability", "ContractWithCustomerLiabilityCurrent"]),
    ("Noncontrolling interest", "instant", ["MinorityInterest"]),
    ("Equity-method investments", "instant", ["EquityMethodInvestments"]),
    ("Stockholders' equity", "instant", ["StockholdersEquity"]),
]


def d(s):
    return date.fromisoformat(s)


def ptype(start, end):
    days = (d(end) - d(start)).days + 1
    for lo, hi, name in ((350, 380, "FY"), (80, 100, "Q"), (170, 195, "6M"), (260, 285, "9M")):
        if lo <= days <= hi:
            return name
    return f"{days}d"


def get(url, ua, dest, refresh):
    if dest.exists() and not refresh and time.time() - dest.stat().st_mtime < 86400:
        return json.loads(dest.read_text(encoding="utf-8"))
    req = urllib.request.Request(url, headers={"User-Agent": ua})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 403:
            sys.exit(f"SEC refused {url} (403). SEC_USER_AGENT must carry a real name and email, "
                     "e.g. 'First Last you@domain.com'.")
        sys.exit(f"SEC returned HTTP {e.code} for {url}")
    time.sleep(0.15)  # stay well under SEC's 10 req/s
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body, encoding="utf-8")
    return json.loads(body)


def load(args):
    if args.json:
        return json.loads(Path(args.json).read_text(encoding="utf-8"))
    ua = os.environ.get("SEC_USER_AGENT", "").strip()
    if not ua:
        sys.exit("SEC_USER_AGENT is not set. SEC requires a contact, e.g.\n"
                 '  $env:SEC_USER_AGENT = "First Last you@domain.com"\n'
                 "or pass --json with a companyfacts file you already have.")
    tickers = get("https://www.sec.gov/files/company_tickers.json", ua, CACHE / "company_tickers.json", args.refresh)
    hit = next((t for t in tickers.values() if t["ticker"].upper() == args.ticker.upper()), None)
    if not hit:
        sys.exit(f"ticker {args.ticker} not in SEC's ticker map")
    cik = f"{int(hit['cik_str']):010d}"
    return get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", ua,
               CACHE / f"companyfacts_{cik}.json", args.refresh)


def collect(facts):
    """-> {label: {period_key: record}} with original and latest value per period."""
    gaap = facts.get("facts", {}).get("us-gaap", {})
    out = {}
    for label, kind, tags in CONCEPTS:
        periods = {}
        for tag in tags:
            units = gaap.get(tag, {}).get("units", {})
            unit = next((u for u in ("USD", "USD/shares", "shares") if u in units), None)
            if not unit:
                continue
            seen = {}
            for f in units[unit]:
                if f.get("form") not in FORMS:
                    continue
                if kind == "instant":
                    if "start" in f:
                        continue
                    key, pt = (f["end"],), "I"
                else:
                    if "start" not in f:
                        continue
                    key, pt = (f["start"], f["end"]), ptype(f["start"], f["end"])
                seen.setdefault(key, []).append((f["filed"], f["val"], f["form"], f.get("accn", ""), pt))
            for key, rows in seen.items():
                if key in periods:  # a higher-priority tag already covers this period
                    continue
                rows.sort()
                vals = {round(r[1], 4) for r in rows}
                periods[key] = {"tag": tag, "unit": unit, "type": rows[0][4],
                                "start": key[0] if len(key) == 2 else "", "end": key[-1],
                                "original": rows[0][1], "orig_filed": rows[0][0], "orig_form": rows[0][2],
                                "latest": rows[-1][1], "latest_filed": rows[-1][0], "latest_form": rows[-1][2],
                                "restated": len(vals) > 1}
        out[label] = (kind, periods)
    return out


def scale(v, unit):
    if v is None:
        return None
    return v if unit == "USD/shares" else v / 1e6


def fmt(v, unit):
    if v is None:
        return ""
    v = scale(v, unit)
    return f"{v:,.2f}" if unit == "USD/shares" else f"{v:,.1f}"


def ltm(periods, use):
    """LTM = last FY + current YTD - prior-year YTD (the banker formula)."""
    fys = sorted((p for p in periods.values() if p["type"] == "FY"), key=lambda p: p["end"])
    if not fys:
        return None, None
    fy = fys[-1]
    fy_end = d(fy["end"])
    ytd = [p for p in periods.values() if p["type"] in ("Q", "6M", "9M")
           and d(p["start"]) == fy_end + timedelta(days=1)]
    if not ytd:
        return fy[use], fy["end"]
    cur = max(ytd, key=lambda p: p["end"])
    target = d(cur["end"]) - timedelta(days=365)
    prior = [p for p in periods.values() if p["type"] == cur["type"] and abs((d(p["end"]) - target).days) <= 10]
    if not prior:
        return None, cur["end"]
    return fy[use] + cur[use] - prior[0][use], cur["end"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ticker", nargs="?")
    ap.add_argument("--json", help="parse a saved companyfacts JSON instead of fetching")
    ap.add_argument("--years", type=int, default=5)
    ap.add_argument("--latest", action="store_true", help="use the latest-filed value, not the original")
    ap.add_argument("--csv", help="write every deduplicated period, long format")
    ap.add_argument("--refresh", action="store_true", help="ignore the 24h cache")
    args = ap.parse_args()
    if not args.ticker and not args.json:
        ap.error("give a ticker or --json")
    sys.stdout.reconfigure(encoding="utf-8")

    facts = load(args)
    data = collect(facts)
    use = "latest" if args.latest else "original"

    fy_ends = sorted({p["end"] for _, ps in data.values() for p in ps.values() if p["type"] == "FY"})[-args.years:]
    print(f"# {facts.get('entityName', args.ticker)} (CIK {facts.get('cik', '?')})")
    print(f"Values: {use} filing. USD $mm, EPS $, shares mm. Columns are fiscal-year END dates.\n")
    print("| Line | " + " | ".join(fy_ends) + " | LTM | Tag |")
    print("|---|" + "---:|" * (len(fy_ends) + 1) + "---|")
    for label, (kind, periods) in data.items():
        if not periods:
            print(f"| {label} | " + " | ".join("" for _ in fy_ends) + " | | not tagged |")
            continue
        unit = next(iter(periods.values()))["unit"]
        if kind == "instant":
            by_end = {p["end"]: p for p in periods.values()}
            cells = [fmt(by_end[e][use], unit) if e in by_end else "" for e in fy_ends]
            last = max(periods.values(), key=lambda p: p["end"])
            ltm_cell = f"{fmt(last[use], unit)} @{last['end']}"
        else:
            by_end = {p["end"]: p for p in periods.values() if p["type"] == "FY"}
            cells = [fmt(by_end[e][use], unit) if e in by_end else "" for e in fy_ends]
            if kind == "avgshares":
                q = [p for p in periods.values() if p["type"] == "Q"]
                last = max(q, key=lambda p: p["end"]) if q else None
                ltm_cell = f"{fmt(last[use], unit)} (Q @{last['end']})" if last else ""
            else:
                v, end = ltm(periods, use)
                ltm_cell = (f"{fmt(v, unit)} @{end}" if v is not None else "") + (" ~" if kind == "eps" else "")
        tags = sorted({p["tag"] for p in periods.values()})
        print(f"| {label} | " + " | ".join(cells) + f" | {ltm_cell} | {', '.join(tags)} |")

    flags = [(label, p) for label, (_, ps) in data.items() for p in ps.values() if p["restated"] and p["type"] == "FY"]
    print("\n## Restated annual periods (original vs latest filing)")
    if not flags:
        print("None in the annual periods shown.")
    for label, p in sorted(flags, key=lambda x: (x[0], x[1]["end"]))[-40:]:
        print(f"- {label}, FY ending {p['end']}: {fmt(p['original'], p['unit'])} ({p['orig_form']} filed {p['orig_filed']})"
              f" -> {fmt(p['latest'], p['unit'])} ({p['latest_form']} filed {p['latest_filed']})")
    print("\n~ = EPS LTM summed across periods; approximate when the share count moved.")
    print("Debt lines are as tagged. Check the debt footnote for revolver, finance leases and post-quarter refinancings.")

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["label", "tag", "unit", "type", "start", "end", "original", "orig_form", "orig_filed",
                        "latest", "latest_form", "latest_filed", "restated"])
            for label, (_, periods) in data.items():
                for p in sorted(periods.values(), key=lambda p: (p["end"], p["start"])):
                    w.writerow([label, p["tag"], p["unit"], p["type"], p["start"], p["end"],
                                scale(p["original"], p["unit"]), p["orig_form"], p["orig_filed"],
                                scale(p["latest"], p["unit"]), p["latest_form"], p["latest_filed"], p["restated"]])
        print(f"\nwrote {args.csv}")


if __name__ == "__main__":
    main()
