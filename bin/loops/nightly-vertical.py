#!/usr/bin/env python3
"""Nightly BMW vertical rotation - deterministic lane picker (Class C, no LLM).

`JARVIS-Agent-Bmw-Nightly` fires six nights a week and has to sweep a different
vertical each night. Which vertical is a pure function of the weekday, so it is
decided HERE, in ~40ms, and never by the model: a model asked to "work out which
night it is" gets it wrong on the boundary nights and silently re-sweeps a lane
it already did, which reads as productive work and is not.

Tuesday is deliberately absent. `JARVIS-Agent-Bmw` already runs the weekly
Mercedes-driven lead-gen pass at Tuesday 06:00, and `_runner.ps1` resolves a
multi-task agent with `Select-Object -First 1` - so both fires share one daily
budget. Leaving Tuesday to the existing run means the nightly lane never has to
split a budget with it.

Usage:
    python bin/loops/nightly-vertical.py            # tonight's lane
    python bin/loops/nightly-vertical.py --date 2026-09-04
    python bin/loops/nightly-vertical.py --all      # print the whole rotation
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
BMW_DIR = REPO / "JARVIS" / "wiki" / "raw" / "agents" / "bmw"
DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"

# The size band below is WIDER than bmw.md's standing default ($5M-$250M rev,
# 25-500 headcount). Kenneth overrode it on 2026-08-27 after the first
# financial-services sweep returned zero qualifying leads in four of the eight
# verticals he asked for: mid-market PE/VC/hedge-fund GPs run 8-40 people and
# fall under the floor, while every S&T desk big enough to matter sits inside an
# F500 bank and fails the "no in-house AI team" test. bmw.md explicitly makes
# the target shape yield to an explicit request, so this is an override, not a
# violation. Everything else in the gate stands unchanged, and two things are
# NOT negotiable on any lane: NJ/NY-only HQ, and a real named DM with a real
# number. A row without both is not shipped, ever.
LANES = {
    "Wednesday": {
        "slug": "accounting",
        "name": "Accounting",
        "sub_segments": "regional CPA / tax / audit / advisory firms",
        "band": "$5M-$250M revenue, 25-600 headcount",
        "titles": "Managing Partner, Managing Member, CEO, COO, Firm Administrator, Director of Operations, Controller",
        "sources": [
            "Accounting Today M&A coverage (accountingtoday.com) - dated, named, weekly",
            "CPA Practice Advisor mergers-acquisitions section",
            "ROI-NJ and NJBIZ finance sections",
            "NJCPA member and classified directories (njcpa.org)",
            "NJBIZ annual Top NJ Accounting Firms ranking table",
        ],
        "note": (
            "Highest-yield lane in the whole rotation and the reason the rotation exists. "
            "The NJ/NY accounting M&A wave publishes a dated, named integration signal "
            "almost weekly. A merger IS the buying signal: two workpaper conventions, two "
            "client-file systems, two staffs. Screen hard for a PE sponsor - a "
            "sponsor-backed firm usually has a transformation function, which is a "
            "no-in-house-AI-team disqualifier."
        ),
    },
    "Thursday": {
        "slug": "ib-pe",
        "name": "Investment Banking + Private Equity",
        "sub_segments": "boutique / middle-market M&A advisory, ESOP and valuation shops, lower-mid-market PE sponsors",
        "band": "10-500 headcount (floor dropped from 25 - GP and boutique-IB teams run 15-40)",
        "titles": "CEO, President, Managing Partner, Managing Director, Head of Operations, CFO/COO, Director of Business Development",
        "sources": [
            "SEC Form ADV via adviserinfo.sec.gov - START HERE for any PE sponsor or registered adviser. "
            "Item 1-F(1) gives the principal-office state (settles the NJ/NY gate) and Item 1-F(3) gives a "
            "firm-declared telephone. One filing clears footprint + phone. See the lane note for the "
            "PDF-reading caveat",
            "Axial NJ/NY investment-bank and M&A-advisory directories (axial.net)",
            "ROI-NJ finance section - DAK Group and peers announce closed deals there",
            "PitchBook / Crunchbase advisor profiles for team size",
            "Firm 'Our Team' and 'Transactions' pages (primary)",
            "FINRA BrokerCheck for broker-dealer-registered advisory shops",
        ],
        "note": (
            "The signal is deal velocity, not headcount: a closed-deal announcement plus a "
            "same-quarter analyst or associate hire means execution capacity is behind "
            "origination. That is the CIM-drafting / diligence-tracker / buyer-list pitch. "
            "Kenneth's Acquisition Network M&A-sourcing internship is the credibility opener "
            "on this lane; use it. "
            "THE BUYER INSIDE A FUND IS NEVER THE FUND (learned 2026-08-27): a PE GP is 15-40 "
            "people with almost no addressable ops load of its own. What is sellable sits in "
            "ONE seat - the head of portfolio operations - because an add-on-heavy sponsor "
            "carries repeated post-close integration plus LP and portfolio reporting. Search "
            "the TITLE FAMILY, not the company name; searching by company finds the deal team "
            "and stops. Same shape on the boutique-IB side: the ops owner is often a Director "
            "of Finance or firm administrator, and where NO ops-titled seat exists at all "
            "(DAK Group is the worked example) that absence IS the opener - the workflow pain "
            "has no owner. "
            "PHONE REALITY: operating companies publish a main line ~10/10 of the time; funds "
            "about half, and aggregators hold only MASKED PARTIALS which are not phone numbers "
            "and are never completed by inference. Go to Form ADV instead. "
            "ADV PDF CAVEAT: this box has no pypdf/pdfminer and WebFetch cannot read a PDF - "
            "fetch the ADV, then decode the saved bytes with zlib + a text-operator scrape "
            "(working script: python bin/loops/adv-extract.py <saved.pdf> <out.txt>). Read Item 1-F(3) "
            "specifically; the Schedule D branch-office numbers repeat and will mislead you."
        ),
    },
    "Friday": {
        "slug": "hedgefund-st",
        "name": "Hedge Funds + Sales & Trading",
        "sub_segments": "independent broker-dealers, prop and agency trading desks, hedge-fund and asset managers, outsourced-trading providers",
        "band": "10-500 headcount",
        "titles": "CEO, President, COO, Chief Compliance Officer, Head of Trading, Director of Operations, CTO-without-a-team",
        "sources": [
            "FINRA BrokerCheck firm search - the authoritative NJ/NY broker-dealer roster",
            "SEC Form ADV via adviserinfo.sec.gov (AUM, employee counts, NJ/NY principal office)",
            "MSRB registrant lists for municipal underwriters",
            "Alternatives Watch, HFM, Traders Magazine for dated firm news",
            "GlobeNewswire / PR Newswire firm releases",
        ],
        "note": (
            "Thinnest lane - say so honestly in the funnel rather than padding. The band "
            "splits this segment badly: sub-25-person funds have no ops load to sell, and "
            "multi-billion shops run in-house quant/dev. The qualifying shape is the "
            "INDEPENDENT BROKER-DEALER and the outsourced-trading or fund-services provider, "
            "not the fund. Form ADV is the unlock - it lists the principal office state and "
            "an employee count, so the NJ/NY + size gate can be cleared from one filing. "
            "Every lead here is compliance-bound: MSRB/FINRA books-and-records constrains any "
            "tooling, so lead with that."
        ),
    },
    "Saturday": {
        "slug": "vc-startups",
        "name": "Venture Capital + Startups",
        "sub_segments": "NJ/NY VC and growth-equity firms, and their funded portfolio companies in NON-engineering-heavy sectors",
        "band": "10-500 headcount",
        "titles": "Managing Partner, General Partner, Platform/Operating Partner, Chief of Staff, COO, Head of Operations",
        "sources": [
            "ROI-NJ tech section and NJEDA / NJ CSIT funding announcements",
            "AlleyWatch daily NY funding report (alleywatch.com) - dated, itemised",
            "Crunchbase / Tracxn NJ-NY funding rounds, last 90 days",
            "NJ Tech Council and NY Tech Alliance member lists",
            "Firm portfolio pages (primary) for the operating-partner seat",
        ],
        "note": (
            "Two distinct buyers, do not conflate them. The VC FIRM is 8-25 people and buys "
            "almost nothing - its one real seat is the platform/operating partner, who buys "
            "on behalf of the portfolio. The PORTFOLIO COMPANY is the actual account, but a "
            "funded software startup has in-house engineering and fails the gate. So screen "
            "FOR funded NJ/NY companies in ops-heavy NON-software sectors: healthcare "
            "services, logistics, food and beverage, consumer brands, life-sciences "
            "services. A Series A/B in one of those is a genuine lead; a Series A dev-tools "
            "company is not."
        ),
    },
    "Sunday": {
        "slug": "financial-services",
        "name": "Financial Services (RIA / banking / insurance / fund administration)",
        "sub_segments": "registered investment advisors and wealth managers, community banks and credit unions, insurance brokers and agencies, fund administrators and third-party administrators",
        "band": "$5M-$250M revenue, 25-600 headcount",
        "titles": "CEO, President, COO, Chief Operating Officer, Director of Operations, Chief Compliance Officer, Firm Principal",
        "sources": [
            "SEC Form ADV (adviserinfo.sec.gov) - NJ/NY RIAs with principal office in footprint",
            "FDIC BankFind + NCUA credit-union locator for NJ/NY institutions",
            "AdvisorHub, WealthManagement.com, Citywire RIA M&A coverage",
            "NJ DOBI and NY DFS licensee registries for insurance producers",
            "NAPFA and Fee-Only Network firm directories",
        ],
        "note": (
            "Second-richest lane after accounting, and the same mechanic drives it: RIA "
            "roll-up M&A is relentless and every deal is published with names and dates. "
            "The strongest single signal in this whole rotation is a NEWLY APPOINTED COO at "
            "a firm that closed an acquisition in the same quarter - that seat often did not "
            "exist before the deal, and its occupant has a 90-day window to name their own "
            "problems. Everything here is GLBA-covered: pitch on-prem or retrieval-bounded "
            "architecture, never 'send us your client list'."
        ),
    },
    "Monday": {
        "slug": "real-estate",
        "name": "Real Estate (standing priority)",
        "sub_segments": "independent non-franchise brokerages 8-60 agents, property managers, title and mortgage shops",
        "band": "8-60 agents for brokerages; judge on ops-heaviness and deal volume, not the revenue band",
        "titles": "Broker/Owner, Managing Broker, Broker of Record, Principal, Team Lead, Director of Operations, Office Manager",
        "sources": [
            "eCode360 municipal-ordinance sweep - bin/loops/_ecode_sweep.py, 510 NJ munis, free and unauthenticated",
            "The per-municipality /<CODE>/laws NEW LAWS ledger (adoption dates + affected chapters)",
            "NJ REC/DOBI licensee registry (Imperva-blocked from this box - needs the browser-use harness)",
            "NY DOS Division of Licensing Services public search",
            "NJMLS / local Realtor association directories",
        ],
        "note": (
            "The deepest existing corpus by far - dedupe is the main risk, not discovery. "
            "SUBSTRING-ONLY DEDUPE IS RETIRED (2026-08-04: 'Shire Realty' hid behind "
            "'Berkshire'); use exact-name plus normalized-stem matching. Firms this size "
            "issue no press, so the town-ordinance channel beats firm-press economically: "
            "sweep once, sell to every firm farming that town, and rank by ordinance "
            "adoption date. Read the ordinance PDF before scoring it - 8 of 20 sampled "
            "chapter titles on 2026-08-12 were mis-sells (a 'Property Maintenance' "
            "amendment that regulates bamboo)."
        ),
    },
}

ROTATION = ["Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "Monday"]


def corpus_stats() -> dict:
    """Count what the dedupe corpus already holds, so the lane brief can state it."""
    companies: set[str] = set()
    csv_files = 0
    if BMW_DIR.is_dir():
        for p in sorted(BMW_DIR.glob("*.csv")):
            csv_files += 1
            try:
                with p.open(encoding="utf-8", newline="") as fh:
                    for row in csv.DictReader(fh):
                        name = (row.get("company") or "").strip()
                        if name:
                            companies.add(name.lower())
            except Exception:
                continue

    deals = 0
    if DEALS.is_file():
        try:
            deals = len(json.loads(DEALS.read_text(encoding="utf-8")).get("deals", []))
        except Exception:
            deals = -1

    return {"csv_files": csv_files, "unique_companies": len(companies), "pipeline_deals": deals}


def render(day: str, stats: dict) -> str:
    lane = LANES[day]
    out = [
        f"NIGHTLY VERTICAL: {lane['name']}",
        f"slug           : {lane['slug']}",
        f"weekday        : {day}",
        f"sub-segments   : {lane['sub_segments']}",
        f"size band      : {lane['band']}   (Kenneth's 2026-08-27 override - see header)",
        f"geo            : NEW JERSEY / NEW YORK ONLY - hard gate, non-negotiable",
        f"DM title family: {lane['titles']}",
        "",
        "PRIMARY SOURCES (sweep in this order):",
    ]
    out += [f"  {i}. {s}" for i, s in enumerate(lane["sources"], 1)]
    out += [
        "",
        "LANE NOTE:",
        f"  {lane['note']}",
        "",
        "DEDUPE CORPUS (every company below is already taken - check before you ship):",
        f"  {stats['csv_files']} BMW CSVs, {stats['unique_companies']} unique companies",
        f"  {stats['pipeline_deals']} deals already in areas/auctus/lambo/deals.json",
        f"  corpus dir: JARVIS/wiki/raw/agents/bmw/",
        "",
        f"OUTPUT SLUG: {dt.date.today().isoformat()}-njny-{lane['slug']}",
    ]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="YYYY-MM-DD override (defaults to today)")
    ap.add_argument("--all", action="store_true", help="print the full weekly rotation and exit")
    args = ap.parse_args()

    if args.all:
        for d in ROTATION:
            print(f"{d:<10} -> {LANES[d]['name']}")
        print(f"{'Tuesday':<10} -> (reserved: JARVIS-Agent-Bmw weekly Mercedes-driven run at 06:00)")
        return 0

    if args.date:
        try:
            today = dt.date.fromisoformat(args.date)
        except ValueError:
            print(f"ERROR: --date must be YYYY-MM-DD, got {args.date!r}", file=sys.stderr)
            return 2
    else:
        today = dt.date.today()

    day = today.strftime("%A")
    if day not in LANES:
        # Tuesday. The weekly Mercedes-driven run owns this night; exiting non-zero
        # is what tells the prompt to stand down rather than invent a lane.
        print(
            f"NO NIGHTLY LANE for {day} - JARVIS-Agent-Bmw already runs the weekly "
            f"Mercedes-driven pass at 06:00. Stand down; do not sweep.",
        )
        return 3

    print(render(day, corpus_stats()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
