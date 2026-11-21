# -*- coding: utf-8 -*-
"""BBVA 2027 GTB Advisory Data & AI Summer Internship (LinkedIn 4485772562): ATS + plain-voice pass.

Kenneth 2026-11-11: "edit the resume with the job description but make it get past the ATS
but dont make it read or sound like AI".

Base: make_all.bbva_gtb (same blocks, same read order). Kept in its own module so this pass
does not touch make_all.py / content.py while another OUTCRY thread is editing them.

What changed vs bbva_gtb:
  1. Posting vocabulary where it is TRUE for Kenneth: data pipeline, datasets, forecasting /
     predictive model, historical data, generative AI, automation, SQL.
  2. Voice: no em-dashes, no "architected", no "rather than" contrasts, no "leaks that
     inflate"; plain verbs, numbers unchanged.
  3. Two NEW skill tokens, both flagged to Kenneth before he submits:
       - "SQL (Postgres/Supabase)": his whole stack is Postgres/Supabase/Neon; the repo holds
         his migrations and SQL runs (PropSignal 027/028, Neon).
       - "dashboards": he built the WOW Brand lead cockpit, the /pipeline KPI board and the
         markets terminal. If he would not defend this in an interview, delete it.
     Still NOT claimed: Tableau, Data Studio, Google Apps Script, machine learning, NLP, cloud.
Every number is copied from content.py unchanged.

    py -3 bin/resume/tailor_bbva_gtb_ats.py          # fit + docx + PDF
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_all as M
import content as C

NAME = "bbva_gtb_ats"
OUT_NAME = "Lionel, Kenneth Resume - BBVA GTB.docx"

AUCTUS_B = [
    "Founded an AI implementation consultancy that builds AI-enabled solutions, mostly agent systems and process automation, for clients in M&A, real estate, capital markets, and consumer products, paid as a build fee plus a monthly retainer.",
    "Built the company's outbound data pipeline on Next.js, Node, and Postgres (SQL). It finds and checks every lead before routing it, and has produced 970+ verified targets, with 210+ moved into active outreach.",
    "Wrote a rules-based scoring step that filters every lead before contact, and a ranking layer that orders the pipeline by observed buying signals instead of company size and industry.",
    "Shipped 8 working systems so far, including an M&A deal-origination platform, a real-estate distress-scoring engine, a client portal with Stripe billing, and an AI agent layer with keyword and embedding search, on Node, Python, and Postgres.",
]
ALTEGO_B = [
    "Building a consumer identity platform that pairs self-assessment with structured development and a community layer, targeting a 2026 beta.",
    "Run product and go-to-market and design the AI workflows; built the Node and Postgres stack and shipped a V1 web app where a generative AI mentor calls tools to schedule focus blocks and rebuild a user's weekly plan.",
]
FOMC_META = dict(C.FOMC, sub="Predictive Model of Federal Reserve Rate Decisions (Python)")
FOMC_B = [
    "Developed an ordered-logit forecasting model of Fed rate decisions in Python, fitted on 36 years of historical data and tested walk-forward across 233 scheduled meetings: 84.6% directional accuracy vs. a 68.7% always-hold baseline (log loss 0.494, mean absolute error 6.76 bp).",
    "Compared it against the fed funds futures strip and published the result even though the market won, pricing moves 18.5 points better at equal false-alarm cost.",
    "Used point-in-time ALFRED data vintages and refit the model at every step, with baselines fixed before any results, so the accuracy figures are not inflated.",
]
TFLOOR_META = dict(C.TFLOOR, sub="Limit Order Book Simulator, Calibrated to NASDAQ ITCH Data")
TFLOOR_B = [
    "Built a two-sided limit order book simulator in TypeScript, with market-making and execution seats on one shared book and Hawkes order arrivals, plus a Nasdaq-style closing auction and Almgren-Chriss execution benchmarks.",
    "Calibrated it on a dataset of 1.2 million real NASDAQ messages. The data ruled out 5 parameters, and the corrected model passed 59 of 60 stylized-fact checks.",
]
ACQ_META = dict(C.ACQ, sub="Investment Banking Intern, Deal Sourcing")
ACQ_B = [
    "Screened 300+ lower middle-market companies in manufacturing, automotive, transportation, and legacy industrials, working from CIMs and full financial statements.",
    "Moved 100+ opportunities to the pre-LOI stage, ranking the pipeline against each mandate's criteria.",
]
WOW_META = dict(C.WOW, sub="Business Development Intern, Outbound")
WOW_B = [
    "Closed $3M+ in payment processing.",
    "Turned manual prospecting into a repeatable sourcing process and grew the verified database of NY small-business owners from 61 to 1,100+, each record carrying a named owner and a direct phone line plus a sourced reason to call.",
]
SHU_FIN_B = [
    "Processed 70–100 vendor invoices a day through accounts payable in Unimarket and Banner Finance.",
    "Kept the paper trail for each payment, filing and collating the invoice documents.",
]
HSF_B = [
    "Run the fund's pitch process and general meetings and interview new analysts with the Presidents; also organize its speaker events, office visits and networking nights.",
    "Write industrials equity research and pitch ideas to the investment committee; wrote the thesis behind a 200-share allocation to Merck & Co.",
]
CYC_B = [
    "Structure client analysis for the Cramer Connect engagement, turning qualitative findings into frameworks and data-informed decisions.",
    "Build the brand-strategy recommendations behind that engagement, the consulting work that led directly to founding Auctus.",
]
CERTS = (C.CERTS[0], C.CERTS[1].replace(" — ", ": "))
SKILLS = ("Technical: ", "Python, SQL (Postgres/Supabase), Excel; data pipelines, dashboards, and forecasting models; generative AI and multi-agent LLM systems; prompt engineering; API integration; Next.js, React, TypeScript, Node; financial statement analysis and valuation (DCF, comps).")


def build(pt=M.FIT_DEFAULT):
    r = M._r(pt)
    r.header(C.NAME, C.CONTACT)
    M.education(r)
    r.section("Founded Companies")
    M.role(r, C.AUCTUS, AUCTUS_B)
    M.role(r, C.ALTEGO, ALTEGO_B)
    r.section("Projects")
    M.role(r, FOMC_META, FOMC_B)
    M.role(r, TFLOOR_META, TFLOOR_B)
    r.section("Internships & Part-Time Experience")
    M.role(r, ACQ_META, ACQ_B)
    M.role(r, WOW_META, WOW_B)
    M.role(r, C.SHU_FIN, SHU_FIN_B)
    r.section("Leadership")
    M.role(r, C.HSF, HSF_B)
    M.role(r, C.CYC, CYC_B)
    M.skills(r, SKILLS, certs=CERTS)
    return r.save(os.path.join(M.OUT, OUT_NAME))


def text():
    """Every line this page adds, for the slop scorer."""
    rows = CYC_B + AUCTUS_B + ALTEGO_B + FOMC_B + TFLOOR_B + ACQ_B + WOW_B + SHU_FIN_B + HSF_B + [SKILLS[1]]
    return "\n".join(rows)


if __name__ == "__main__":
    if "--text" in sys.argv:
        print(text())
        sys.exit(0)
    import fit as F
    word = F.Word()
    try:
        pt, path = F.fit_one(NAME, build, word)
        if pt is None:
            print("OVERFLOWS one page even at %.2fpt" % F.PT_MIN)
            sys.exit(1)
        pdf = word.to_pdf(path)
        bottom, page_h = F.ink_extent(pdf)
        print("%s %.2fpt  bottom slack %.2f\"" % (os.path.basename(path), pt, page_h - bottom))
        print("PDF:", pdf)
    finally:
        word.quit()
