# -*- coding: utf-8 -*-
"""ATS + plain-voice pass over the 11-11 tailored resumes (Kenneth 2026-11-11: "edit the resume with
the job description but make it get past the ATS but dont make it read or sound like AI" ... "yes do it
for all of them").

How it works: each target reuses an existing make_all builder (its blocks and read order, unchanged),
and every line it writes goes through two maps on the way to the page:
  1. OVERRIDES[target]: posting-specific wording (the posting's own terms, only where true).
  2. PLAIN: the shared plain-voice rewrite of a content.py bullet (no em-dashes, no "architected",
     no "rather than" contrasts, plain verbs). Facts and numbers are unchanged.
Lines are matched by a NEEDLE (a substring unique to that content.py bullet), so a content.py edit
that changes a bullet simply stops matching and the line falls back to an em-dash fix, logged.
Nothing here edits make_all.py or content.py (another thread owns them today).

New claims beyond content.py, all flagged to Kenneth: SQL (BBVA GTB only), dashboards (GTB only),
PowerPoint and Word (decks: Unity partnership decks, HSF pitch decks).

    py -3 bin/resume/ats_plain.py                  # every target: fit + docx + PDF
    py -3 bin/resume/ats_plain.py stfs trillium    # some
    py -3 bin/resume/ats_plain.py --text stfs      # print the page's lines (for the slop scorer)
"""
import os, sys, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_resume as B
import make_all as M

OUT = r"C:\Users\lionelke\Downloads\Resumes - ATS 11-11"
EMD = "\u2014"

PLAIN = [
    ("customer concentration, and acquisition fit", "Screened 300+ lower middle-market targets in manufacturing, automotive, transportation, and legacy industrials, reading CIMs, P&Ls, and full financial statements to judge business quality, earnings durability, customer concentration, and acquisition fit."),
    ("earnings durability, and acquisition fit", "Screened 300+ lower middle-market targets in manufacturing, automotive, transportation, and legacy industrials, reading CIMs, P&Ls, and full financial statements to judge business quality, earnings durability, and acquisition fit."),
    ("via CIMs, P&Ls, and full financial statements.", "Screened 300+ lower middle-market targets in manufacturing, automotive, transportation, and legacy industrials using CIMs, P&Ls, and full financial statements."),
    ("by synthesizing diligence findings", "Moved 100+ opportunities to the pre-LOI stage by pulling together diligence findings, weighing upside and downside drivers, and ranking the pipeline against mandate criteria."),
    ("Advanced 100+ opportunities to the pre-LOI stage, prioritizing", "Moved 100+ opportunities to the pre-LOI stage, ranking the pipeline against mandate criteria."),
    ("Held the sector-level view", "Formed the sector view behind sourcing decisions (where fragmentation, succession risk, and multiple spreads made a vertical worth working) and turned it into each week's target list."),
    ("Rebuilt guest acquisition from manual prospecting", "Turned manual prospecting into a repeatable sourcing process and grew the verified pool of NY small-business owners from 61 to 1,100+, each record carrying a named owner, a direct phone line, and a sourced reason to call."),
    ("Built the packaging process behind 1,100+", "Built the process behind 1,100+ individually researched outreach packets (an invite email plus a call script, each tied to a specific detail about that owner's business), replacing the generic templates the team sent by hand."),
    ("built a 970+ target outbound pipeline in-house", "Founded an AI implementation consultancy that builds custom software, automations, and AI agent systems for clients in M&A, real estate, capital markets, and consumer products; built a 970+ target outbound pipeline in-house."),
    ("sold on a build fee plus a monthly retainer", "Founded an AI implementation consultancy that builds custom software, automations, and AI agent systems for clients in M&A, real estate, capital markets, and consumer products, paid as a build fee plus a monthly retainer."),
    ("Architected and shipped the outbound system", "Built the outbound system on Next.js, Node, and Postgres: a multi-agent pipeline that sources, verifies, and routes leads, and has produced 970+ verified targets and moved 210+ into active outreach."),
    ("Built the outbound engine end to end", "Built the outbound engine end to end (sourcing, decision-maker verification, and multi-channel outreach), producing 970+ verified NJ/NY targets and moving 210+ into active outreach."),
    ("deterministic evidence gate", "Built a rules-based gate that scores and filters every lead before contact, plus an intent layer that ranks the pipeline by observed buying signals instead of company size and industry."),
    ("deal origination, distress scoring", "Shipped 8 working systems, including deal origination, distress scoring, and a client portal with Stripe billing, on Node and Postgres backends, each scoped from gap research across 10+ industries."),
    ("discovery calls with owner-operators", "Shipped 8 working systems, including an M&A deal-origination platform, a real-estate distress-scoring engine, and a client portal with Stripe billing, on Node and Postgres backends, scoped from gap research across 10+ industries and discovery calls with owner-operators."),
    ("hybrid keyword and embedding retrieval", "Shipped 8 working systems so far, including an M&A deal-origination platform, a real-estate distress-scoring engine, a client portal with Stripe billing, and an agent layer with keyword and embedding search, on Node, Python, and Postgres."),
    ("toward a 2026 beta", "Building a consumer identity platform that pairs self-assessment with structured development and a community layer, aiming for a 2026 beta."),
    ("organized into three product worlds", "Building a consumer identity platform that pairs self-assessment with structured development and a community layer, targeting a 2026 beta."),
    ("architected the Node and Postgres stack behind the V1 web app", "Run product strategy, AI workflow design, and go-to-market; built the Node and Postgres stack behind the V1 web app."),
    ("whose LLM mentor runs a tool-calling layer", "Run product strategy, AI workflow design, and go-to-market; built the Node and Postgres stack and shipped a V1 web app where an LLM mentor calls tools to schedule focus blocks and rebuild a user's weekly plan."),
    ("baseline, on point-in-time ALFRED", "Built an ordered-logit model of the Fed's reaction function in plain Python, fitted on 36 years of decisions and tested walk-forward across 233 scheduled meetings: 84.6% directional accuracy vs. a 68.7% always-hold baseline, using point-in-time ALFRED data filtered by publication date."),
    ("0.494 log loss, and 6.76 bp", "Built an ordered-logit model of the Fed's reaction function in plain Python, fitted on 36 years of decisions and tested walk-forward across 233 scheduled meetings: 84.6% directional accuracy vs. a 68.7% always-hold baseline (log loss 0.494, mean absolute error 6.76 bp)."),
    ("rather than a baseline it could beat", "Compared it against the fed funds futures strip, not an easy baseline, and published the loss: the market prices moves 18.5 points better at equal false-alarm cost."),
    ("Closed the three leaks", "Avoided the three shortcuts that inflate published Fed-prediction accuracy: used point-in-time ALFRED vintages filtered on publication date, refit at every step, and fixed baselines before seeing results."),
    ("with self-trade prevention, Hawkes-process arrivals", "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process arrivals, and a Nasdaq-style closing auction. Execution is scored against Almgren-Chriss implementation-shortfall benchmarks."),
    ("power-law quote placement", "Built a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process order arrivals, power-law quote placement, and a Nasdaq-style closing auction with pro-rata rationing."),
    ("Hawkes arrivals, Nasdaq-style closing auction, Almgren-Chriss", "Built a two-sided limit order book in TypeScript with market-making and execution seats on one shared price-time-priority book, Hawkes arrivals, a Nasdaq-style closing auction, and Almgren-Chriss execution benchmarks."),
    ("superadditive under order splitting", "Scored the execution seat against Almgren-Chriss implementation-shortfall benchmarks after finding that the original market-impact rule punished order splitting: 100 child orders cost 10 times one block, the reverse of the square-root law."),
    ("across three names instead of against its own assumptions", "Calibrated it against 1.2 million messages of real NASDAQ order-book data across three names. The data falsified 5 parameters and exposed 1 missing mechanism, and the corrected model passes 59 of 60 stylized-fact checks across six names."),
    ("which falsified 5 parameters before the corrected model", "Calibrated it against 1.2 million messages of real NASDAQ data. The data falsified 5 parameters, and the corrected model reached 59 of 60 stylized-fact checks."),
    ("set the agenda for general meetings", "Run the fund's pitch process and set the agenda for general meetings, interview incoming analysts with the Presidents, and run its speaker events, office visits, and networking nights."),
    ("general-meeting programming, interview incoming analysts", "Run the fund's pitch process and general meetings, interview incoming analysts with the Presidents, and organize its speaker events, office visits, and networking nights."),
    ("authored the thesis behind a 200-share", "Produce healthcare-sector equity research and pitch investment ideas to the investment committee; wrote the thesis behind a 200-share allocation to Merck & Co."),
    ("defend them against committee challenge", "Develop sector views from company filings, sell-side estimates, and macro data, and defend them when the committee pushes back."),
    ("Publish equity and macro research on market-moving events", "Publish equity and macro research on market-moving events: rate decisions, earnings, and policy."),
    ("Translate each into concise", "Write each one up as a short, thesis-first piece on a weekly deadline."),
    ("Triage the executive task list", "Sort the executive's task list into now and later, keeping leadership focused on the expansion into chartered university clubs."),
    ("Coached through the club's mentorship program", "Coached in the club's mentorship program on financial modeling, pitch decks, presentation delivery, and equity research."),
    ("carrying it through the university's chartering process", "Founding Father of the Seton Hall chapter, the program's first, and leading it through the university's chartering process."),
    ("consolidating eight proposed roles", "Designed the chapter's six-seat officer board, merging eight proposed roles and adding a Head of Communications to handle outreach beyond social media."),
    ("inbound and outbound, in Unimarket", "Processed 70\u2013100 vendor invoices a day through accounts payable, inbound and outbound, in Unimarket and Banner Finance."),
    ("Ran document control for the invoice cycle", "Ran document control for the invoice cycle, filing, printing, and collating the paperwork behind each payment."),
    ("the consulting work that led directly to founding Auctus", "Build the brand-strategy recommendations behind that engagement, the consulting work that led directly to founding Auctus."),
]

GTB_SKILLS = "Python, SQL (Postgres/Supabase), Excel; data pipelines, dashboards, and forecasting models; generative AI and multi-agent LLM systems; prompt engineering; API integration; Next.js, React, TypeScript, Node; financial statement analysis and valuation (DCF, comps)."

# target -> (make_all builder, output label, Technical skills line, {needle: posting-specific line})
TARGETS = {
    "stfs": ("banking", "BBVA STFS",
             "Excel; PowerPoint; three-statement modeling; financial statement analysis and financial reporting; credit and transaction analysis; valuation (DCF, comparable company analysis, precedent transactions); M&A accretion/dilution; accounts payable (Banner Finance, Unimarket); AI (LLM workflow design, prompt engineering); Python.",
             {"earnings durability, and acquisition fit": "Screened 300+ lower middle-market targets in manufacturing, automotive, transportation, and legacy industrials, analyzing CIMs, P&Ls, and full financial statements to judge business quality, earnings durability, and risk before acquisition fit."}),
    "bnp": ("bnp_gcm", "BNP Paribas GCM",
            "Excel, PowerPoint, Word; financial statement analysis; three-statement modeling; sector and macro analysis across equity and rates (interest rate) markets; valuation (DCF, comparable company analysis, precedent transactions); Python; AI prompt engineering and LLM workflow design.",
            {}),
    "rbc": ("rbc_gm_2028", "RBC Global Markets",
            "Excel, PowerPoint, Word; sector and macro analysis across equity and fixed income (rates); equity research and trade ideas; valuation (DCF, comps); three-statement modeling; financial statement analysis; programming in Python and TypeScript; Node; Postgres.",
            {}),
    "scotia": ("scotia_ib", "Scotiabank IB",
               "Excel; PowerPoint; financial modeling; three-statement modeling; valuation (DCF, comparable company analysis, precedent transactions); M&A accretion/dilution; financial statement analysis; Python; AI prompt engineering and LLM workflow design.",
               {}),
    "trillium": ("trillium", "Trillium",
                 "Python; TypeScript; Excel; market microstructure and execution modeling; sector and macro analysis across equity and rates markets; financial statement analysis; three-statement modeling; valuation (DCF, comps); AI prompt engineering and LLM workflow design.",
                 {"power-law quote placement": "Built a market microstructure simulator: a two-sided limit order book in TypeScript where a market-making seat and an execution seat trade one shared price-time-priority book, with self-trade prevention, Hawkes-process order arrivals, power-law quote placement, and a Nasdaq-style closing auction with pro-rata rationing."}),
    "boc": ("boc_mkd", "Bank of China MKD",
            "Excel; PowerPoint; macro and market analysis (rates, policy, economic indicators); equity research writing; client due diligence and financial statement analysis; valuation (DCF, comps); accounts payable (Banner Finance, Unimarket); Python; AI prompt engineering and LLM workflow design.",
            {}),
    "kalshi": ("founder", "Kalshi",
               "Go-to-market and outbound growth systems; multi-agent LLM system design; prompt engineering; Python, TypeScript, Next.js, React, Node, Postgres/Supabase; API integration; prediction and forecasting models; Excel; valuation (DCF, comps).",
               {}),
}

LOG = []


def _plain(text, overrides):
    for table in (list(overrides.items()), PLAIN):
        hits = [(n, t) for n, t in table if n in text]
        if hits:
            return max(hits, key=lambda h: len(h[0]))[1]
    if EMD in text:
        LOG.append("em-dash fallback: " + text[:70])
        return text.replace(" " + EMD + " ", ", ").replace(EMD, ", ")
    return text


def _sub(s):
    if not s:
        return s
    if s.startswith("6 Pitches " + EMD):
        return s.replace(" " + EMD + " ", ": ", 1)
    return s.replace(" " + EMD + " ", ", ")


def page(target):
    """A builder(pt) for one target: the make_all builder, lines mapped, saved under OUT."""
    builder_name, label, skills_text, overrides = TARGETS[target]
    builder = getattr(M, builder_name)
    out_path = os.path.join(OUT, "Lionel, Kenneth Resume - %s.docx" % label)

    def build(pt=M.FIT_DEFAULT):
        R = B.Resume
        ob, ol, oe, os_, osv = R.bullets, R.line, R.entry, R.entry_split, R.save

        def bullets(self, items, *a, **k):
            return ob(self, [_plain(t, overrides) for t in items], *a, **k)

        def line(self, text, *a, **k):
            if k.get("lead") == "Technical: ":
                text = skills_text
            else:
                text = text.replace(" " + EMD + " ", ": ")
            return ol(self, text, *a, **k)

        def entry(self, left, right, sub=None, *a, **k):
            return oe(self, left, right, _sub(sub), *a, **k)

        def entry_split(self, org, loc, sub, right, *a, **k):
            return os_(self, org, loc, _sub(sub), right, *a, **k)

        R.bullets, R.line, R.entry, R.entry_split = bullets, line, entry, entry_split
        R.save = lambda self, path: osv(self, out_path)
        try:
            return builder(pt)
        finally:
            R.bullets, R.line, R.entry, R.entry_split, R.save = ob, ol, oe, os_, osv
    return build


def text(target):
    lines = []
    R = B.Resume
    ob, ol, osv = R.bullets, R.line, R.save
    R.bullets = lambda self, items, *a, **k: lines.extend(items)
    R.line = lambda self, t, *a, **k: lines.append(t)
    R.save = lambda self, path: path
    try:
        builder_name, _, skills_text, overrides = TARGETS[target]
        R.bullets = lambda self, items, *a, **k: lines.extend(_plain(t, overrides) for t in items)
        R.line = lambda self, t, *a, **k: lines.append(skills_text if k.get("lead") == "Technical: " else t)
        getattr(M, builder_name)(9.0)
    finally:
        R.bullets, R.line, R.save = ob, ol, osv
    return "\n".join(lines)


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    if argv and argv[0] == "--text":
        for t in argv[1:]:
            print(text(t))
        return 0
    names = argv or list(TARGETS)
    import fit as F
    word = F.Word()
    rc = 0
    try:
        for name in names:
            pt, path = F.fit_one(name, page(name), word)
            if pt is None:
                print("%-8s OVERFLOWS one page at %.2fpt" % (name, F.PT_MIN))
                rc = 1
                continue
            pdf = word.to_pdf(path)
            bottom, page_h = F.ink_extent(pdf)
            print("%-8s %.2fpt  slack %.2f\"  %s" % (name, pt, page_h - bottom, os.path.basename(pdf)))
    finally:
        word.quit()
    for l in LOG:
        print(l)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
