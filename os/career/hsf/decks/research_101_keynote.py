# -*- coding: utf-8 -*-
"""HSF -- "How to Research a Company" on the KEYNOTE (Apple-design) template.

Same session, same six modules, same Costco numbers as `research_101.py`. Held constant
on purpose: a template comparison is only readable if the content does not move.

The difference is cadence. The workshop template puts a module on a slide. This one puts
an IDEA on a slide, which is Apple's marketing reveal cadence -- more slides, each one
simpler, each one sayable in a breath. Run:  py decks/research_101_keynote.py

Costco figures: FY2025 Form 10-K, FY ended 2025-08-31, CIK 0000909832, via SEC XBRL.
Total revenue $275,235M; operating income $10,383M; membership fees $5,323M; 81.0M paid
members, 145.2M cardholders, 92.3% US/Canada renewal. Re-pull; never update from memory.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from keynote import Keynote

OUT = os.environ.get("HSF_OUT") or \
    r"C:\Users\lionelke\Downloads\HSF - How to Research a Company (Keynote).pptx"

k = Keynote("How to Research a Company")


# ---------------------------------------------------------------- open
k.cover(
    "How to research\na company.",
    "Six modules, from a ticker you have never heard of to a thesis you can defend.",
    "Hall Street Fund        General Body Meeting        September 17, 2026",
)

k.statement(
    "Research is not reading.\nIt is answering.",
    sub="Reading about a company until you feel informed produces a summary. The market "
        "has already read the summary. The work is answering one question: is this "
        "business worth more than the price says, and why does anyone still disagree?",
    eyebrow="Why this session",
)

k.points("By the end of today", [
    ("Open a company cold", "Take a ticker you have never seen and know what it does."),
    ("Find the money", "Say where profit comes from, not where revenue comes from."),
    ("Pull the real numbers", "Reach the filing itself, not a headline about the filing."),
    ("Name the catalyst", "Point at a dated event that forces the market to re-price."),
    ("Write one sentence", "State the thesis, and state what would prove you wrong."),
], eyebrow="Outcomes")

k.points("Six modules, one question", [
    ("Where to start", None),
    ("The business model", None),
    ("Industry and competition", None),
    ("The financials", None),
    ("Where the information lives", None),
    ("Catalysts, risks and the thesis", None),
], eyebrow="Session map", size=32)


# ---------------------------------------------------------------- 01 start
k.statement(
    "Start with the business,\nnot the stock.",
    sub="The stock is a claim on the business. You cannot value a claim you do not "
        "understand. If you cannot explain it to a roommate in two sentences, you are "
        "not done.",
    eyebrow="Module 01  ·  Where to start",
)

k.points("Five questions that open any company", [
    ("What do they sell?",
     "In plain words. If the company's own description takes a paragraph, that is a "
     "finding."),
    ("Who pays, and why them?",
     "Name the actual customer and the actual alternative. \u201cConsumers\u201d is not "
     "a customer."),
    ("Does it make money?",
     "Revenue is not profit. Find operating income, and find which line produces it."),
    ("Can it keep making money?",
     "What stops a competitor copying this next year? Most companies have no answer."),
    ("Is the price wrong?",
     "Only now does the stock enter. What does today's price assume?"),
], eyebrow="Module 01  ·  The opening move")

k.points("Your first sixty minutes", [
    ("10-K, Item 1  ·  10 minutes",
     "The company describing itself under legal liability. Item 1 and the 1A headers."),
    ("Investor deck  ·  10 minutes",
     "The same story told to persuade. What they brag about is what they think the "
     "stock trades on."),
    ("Latest earnings call  ·  20 minutes",
     "The transcript. Skip to Q&A \u2014 analysts ask the uncomfortable question first."),
    ("Three numbers  ·  10 minutes",
     "Revenue growth, operating margin, and the five-year trend on each. Nothing else."),
    ("Write it down  ·  10 minutes",
     "Two sentences. If you cannot write them, go back to step one."),
], eyebrow="Module 01  ·  Execution")

k.statement(
    "Read the Q&A before\nthe prepared remarks.",
    sub="Management wrote one of them and only answered the other. This one habit "
        "separates people who follow a company from people who researched it.",
    eyebrow="Module 01  ·  The habit",
)


# ---------------------------------------------------------------- 02 model
k.statement(
    "Follow the profit,\nnot the headline.",
    sub="Every company will tell you its revenue. Far fewer will volunteer which part of "
        "the business the profit actually comes from \u2014 and that is the part you "
        "are buying.",
    eyebrow="Module 02  ·  The business model",
)

k.spec("Five models you will meet",
       [("Model", 1.0), ("How it makes money", 1.5), ("Where you see it", 1.2),
        ("What to check first", 1.6)],
       [
           ["Transactional", "Sell a unit, book a sale.", "Retail, autos, restaurants",
            "Volume is visible; pricing power rarely is."],
           ["Recurring", "Sell access, bill on a clock.", "Software, memberships, telecom",
            "Retention is the business. Find churn."],
           ["Marketplace", "Sit between two sides, take a cut.", "Exchanges, payments",
            "Take rate and volume. Both move."],
           ["Asset-based", "Own the asset, rent the capacity.", "Real estate, shipping",
            "Utilization, and where the cycle is."],
           ["Interest spread", "Borrow cheap, lend dearer.", "Banks, insurers, lenders",
            "The rate gap is the margin; credit is the risk."],
       ], eyebrow="Module 02  ·  The model")

k.statement(
    "Most companies run two or three\nat once. Only one carries the profit.",
    sub="And it is usually not the one carrying the revenue. Costco is the cleanest "
        "example of this on the market.",
    eyebrow="Module 02  ·  The point",
)

k.hero_number(
    "51%",
    "of Costco's operating profit is the membership fee.",
    sub="The fee is 1.9% of revenue. Read the top line and Costco is a $275 billion "
        "retailer on a 3.8% margin \u2014 thin and unremarkable. Read the profit and it "
        "is a subscription business that happens to own warehouses.",
    eyebrow="Module 02  ·  Worked example",
    foot="Costco Wholesale Form 10-K, fiscal year ended August 31, 2025  ·  CIK 0000909832",
)

k.spec("What the filing actually says",
       [("Line", 1.1), ("FY2025", 0.8), ("Why it matters", 2.2)],
       [
           ["Total revenue", "$275.2B", "Net sales plus membership fees."],
           ["Membership fees", "$5.32B", "1.9% of revenue, and very nearly cost-free."],
           ["Operating income", "$10.38B", "A 3.8% margin on everything it sells."],
           ["Fees as % of profit", "51%", "Half the profit is the annual fee."],
           ["Renewal rate, US/Canada", "92.3%", "81.0M paid members, 145.2M cardholders."],
       ], eyebrow="Module 02  ·  Costco, FY2025")

k.statement(
    "You are not underwriting\ngrocery margins.",
    sub="You are underwriting renewal rates. Which changes every question you ask next: "
        "is renewal holding, what moves it, what happens to profit if they raise the "
        "fee, and are members growing faster than warehouses?",
    eyebrow="Module 02  ·  What it changes",
)


# ---------------------------------------------------------------- 03 industry
k.statement(
    "Size the pool\nbefore the swimmer.",
    sub="A great company in a shrinking industry still loses. Growth you can explain "
        "beats growth you can only observe.",
    eyebrow="Module 03  ·  Industry and competition",
)

k.points("Three questions, in order", [
    ("How big is the market?",
     "In dollars, this year, for the thing this company actually sells. A deck that "
     "sizes a $2 trillion \u201copportunity\u201d is telling you it cannot size its own."),
    ("How fast is it growing?",
     "And is the company faster or slower? Faster means share gain, and share gain "
     "needs a reason."),
    ("Where does this one sit?",
     "Share, and the direction of share over three to five years. A stable number three "
     "is a different business from a shrinking number one."),
], eyebrow="Module 03  ·  The market")

k.spec("Where durability comes from",
       [("Source", 1.0), ("What it means", 2.0), ("Seen in", 1.2)],
       [
           ["Scale", "Cost per unit falls with size, so the biggest can price where "
                     "others cannot follow.", "Costco, UPS, TSMC"],
           ["Switching costs", "Leaving is expensive or risky, so customers stay past "
                               "the point of preference.", "Core banking, ERP, EMR"],
           ["Network effects", "Each user makes it better for the next, so the lead "
                               "compounds.", "Exchanges, marketplaces"],
           ["Brand", "The buyer pays more for the same physical thing, repeatedly.",
            "Luxury, spirits, staples"],
           ["Regulatory / IP", "A licence, patent or approval legally excludes the "
                               "competitor.", "Pharma, utilities, rails"],
       ], eyebrow="Module 03  ·  Durability")

k.statement(
    "Write the sentence a rival\nwould have to say to take this.",
    sub="If it is easy to write, there is no moat. And name the evidence, not the "
        "adjective: gross margin holding over five years, price raised without losing "
        "volume, share stable against a named competitor.",
    eyebrow="Module 03  ·  The test",
)


# ---------------------------------------------------------------- 04 financials
k.statement(
    "A level tells you where they are.\nA trend tells you where they are going.",
    sub="You do not need to build a model today. You need to read five years of three "
        "statements and notice what changed \u2014 then find out why.",
    eyebrow="Module 04  ·  The financials",
)

k.points("Three statements, three questions", [
    ("Income statement \u2014 did they make money?",
     "Revenue down to net income over a period. Also the most manageable of the three, "
     "which is exactly why you do not stop here."),
    ("Balance sheet \u2014 what do they own and owe?",
     "One instant in time. Debt lives here, and debt is what turns a bad year into a "
     "permanent loss."),
    ("Cash flow \u2014 did the money show up?",
     "Net income is an opinion; operating cash flow is closer to a fact."),
], eyebrow="Module 04  ·  The statements", numbered=False)

k.statement(
    "Compare five years of profit\nagainst five years of cash.",
    sub="If profit keeps rising and cash does not, you have found your question. It is "
        "the single most useful check a beginner can run, and it takes ten minutes.",
    eyebrow="Module 04  ·  The check",
)

k.spec("Four numbers on the business",
       [("Number", 1.2), ("What it tells you", 1.9), ("The red flag", 1.9)],
       [
           ["Revenue growth", "Whether the business is getting bigger, and how fast.",
            "Growth slowing while the story stays the same."],
           ["Gross margin", "Pricing power and input costs, in one number.",
            "A steady decline. It rarely reverses on its own."],
           ["Operating margin", "What is left after actually running the business.",
            "Margin bought by cutting R&D or marketing."],
           ["Free cash flow", "Cash the owners could actually take out.",
            "Negative for years, with no explanation you believe."],
       ], eyebrow="Module 04  ·  The pull, 1 of 2")

k.spec("Four numbers on the risk",
       [("Number", 1.2), ("What it tells you", 1.9), ("The red flag", 1.9)],
       [
           ["Return on capital", "Whether growth is worth funding at all.",
            "Below the cost of capital: growth destroys value."],
           ["Net debt / EBITDA", "Room before one bad year becomes permanent.",
            "Rising into a downturn, or near a covenant."],
           ["Share count", "Whether your slice is growing or shrinking.",
            "Creeping up every year. You are being diluted."],
           ["Guidance vs. actual", "Whether management can forecast its own business.",
            "A pattern of missing, then re-basing the target."],
       ], eyebrow="Module 04  ·  The pull, 2 of 2")

k.points("How to read five years", [
    ("Direction before level",
     "A 12% margin rising from 8% and a 12% margin falling from 20% are opposite "
     "businesses wearing the same number."),
    ("Find the year it broke",
     "Then go read that year's filings and calls. The explanation is almost always "
     "there, in management's own words."),
    ("Normalize out loud",
     "A pandemic, an acquisition, a one-time charge. Say what you are adjusting and "
     "why, and keep the unadjusted number visible."),
], eyebrow="Module 04  ·  Interpretation")


# ---------------------------------------------------------------- 05 sources
k.statement(
    "Go to the filing.\nAlways go to the filing.",
    sub="Almost everything you need is free, public, and written by the company under "
        "legal liability. The skill is knowing which document answers which question.",
    eyebrow="Module 05  ·  Where the information lives",
)

k.spec("What the company files",
       [("Source", 1.1), ("Best for", 2.0), ("Watch out", 1.9)],
       [
           ["10-K", "The business explained by the company, under liability.",
            "Long. Read Item 1, 1A and 7, plus the segment note."],
           ["10-Q", "What changed in the last three months.",
            "Unaudited, and seasonal businesses look strange."],
           ["8-K", "Acquisitions, CEO changes, guidance cuts: the surprises.",
            "You have to be watching. Nothing tells you one landed."],
           ["Proxy (DEF 14A)", "How management is paid, so what they optimize for.",
            "The most under-read document in the stack."],
       ], eyebrow="Module 05  ·  The hierarchy, 1 of 2")

k.spec("What everyone else publishes",
       [("Source", 1.1), ("Best for", 2.0), ("Watch out", 1.9)],
       [
           ["Earnings call", "The Q&A, where analysts ask what was avoided.",
            "Prepared remarks are marketing. Start at the Q&A."],
           ["Investor relations", "The cleanest version of management's story.",
            "It is a sales document. Verify every figure."],
           ["Bloomberg", "Comparables, estimates, ownership, supply chain, fast.",
            "Consensus is a starting point, never a view."],
           ["Sell-side research", "Framing, vocabulary, the questions being asked.",
            "Read the reasoning, ignore the rating."],
       ], eyebrow="Module 05  ·  The hierarchy, 2 of 2")

k.two_up("The terminal, and the free stack",
         ("On Bloomberg", [
             "DES \u2014 company description, business and segments",
             "FA \u2014 the statements, five years, side by side",
             "RV \u2014 the comparable-company table",
             "ANR \u2014 analyst recommendations and target spread",
             "GP \u2014 the price graph, for finding the year it broke",
             "SPLC \u2014 supply chain: who they buy from and sell to",
         ]),
         ("Free, and often better", [
             "SEC EDGAR full-text search \u2014 search a phrase across every filing "
             "ever made, and find who else says it",
             "The company IR site \u2014 decks, transcripts, the filing archive, and "
             "the next earnings date",
             "FRED \u2014 the macro series under an industry: rates, housing starts, "
             "freight, employment",
             "The 10-K itself \u2014 free on EDGAR the day it is filed, identical to "
             "what a portfolio manager reads",
         ]),
         eyebrow="Module 05  ·  The toolkit")

k.statement(
    "Every number needs a source\nyou personally opened.",
    sub="\u201cI saw it on a screener\u201d is how a pitch dies in the first question. "
        "One unsourced number taints every other number on the page.",
    eyebrow="Module 05  ·  The standard",
)


# ---------------------------------------------------------------- 06 thesis
k.statement(
    "Being right is not enough.",
    sub="Something has to happen that makes the market agree with you. Undervalued with "
        "no catalyst can stay undervalued for years \u2014 and you have to say in "
        "advance what would prove you wrong.",
    eyebrow="Module 06  ·  Catalysts, risks and the thesis",
)

k.points("A catalyst passes all three", [
    ("Dated", "You can name the quarter it happens in. \u201cEventually\u201d is not a "
              "catalyst."),
    ("Material", "It moves earnings or the multiple enough to matter. Most news does "
                 "neither."),
    ("Not priced in", "If everyone already expects it, you are paying for it."),
], eyebrow="Module 06  ·  Catalysts")

k.points("Where risk actually lives", [
    ("Business", "The moat erodes, a key customer leaves, the product is displaced."),
    ("Financial", "Debt comes due into a weak year and cash flow will not cover it."),
    ("Industry", "The pool shrinks, or the cycle turns against everyone in it."),
    ("Management", "Capital allocated badly, incentives pointed at the wrong metric."),
    ("Valuation", "You are right about the business and still lose, because the price "
                  "already assumed it."),
], eyebrow="Module 06  ·  Risk", numbered=False)

k.statement(
    "Two consecutive quarters of renewal\nbelow 90% and I am out.",
    sub="That is a kill condition: one sentence, written before you pitch, naming the "
        "observable event that means you were wrong. A thesis without one is a hope. A "
        "risk slide that lists nine risks ranks none of them.",
    eyebrow="Module 06  ·  The kill condition",
)

k.lede(
    "It all becomes one sentence.",
    "I recommend BUY or SELL on this company because of what I believe about the "
    "business that the price does not, which the market is missing because of why the "
    "disagreement exists \u2014 and I will know I am wrong if the kill condition fires.",
    eyebrow="Module 06  ·  The output",
    aside="The call. The variant view. Why the disagreement exists. The kill condition. "
          "Everything else \u2014 the model, the comps, the slides \u2014 exists to "
          "make this one sentence believable.",
)

k.two_up("How student research usually dies",
         ("What good looks like", [
             "A thesis in one sentence, on the first slide, before any evidence.",
             "Every number traced to a filing you opened, cited by form and fiscal year.",
             "A bear case you wrote, ranked, with the two risks that matter named.",
             "A dated catalyst \u2014 you can say which quarter it lands in.",
             "A kill condition that would genuinely make you exit.",
         ]),
         ("How it dies", [
             "Forty slides of background, no recommendation until slide thirty-nine.",
             "A number nobody can source, which one question exposes.",
             "Nine generic risks, ranked by nothing, believed by no one.",
             "\u201cUndervalued\u201d with no event that would make anyone else notice.",
             "No condition under which you would change your mind.",
         ]),
         eyebrow="Module 06  ·  Standards")


# ---------------------------------------------------------------- the dark moment
# The ONE dark slide the template allows. It earns it: this is the line the room should
# leave with, and the field change is what makes them look up.
k.dark_moment(
    "Open one 10-K this week\nand read Item 1.",
    sub="That single habit puts you ahead of most people who say they follow "
        "markets. Everything else here is a refinement of it.",
    eyebrow="If you do nothing else",
)


# ---------------------------------------------------------------- close
k.points("Before the next meeting", [
    ("Two sentences", "What the company does, and where the profit comes from."),
    ("Five years, two numbers", "Revenue growth and operating margin, typed by you, "
                                "from the filings."),
    ("One competitor", "Named, and one sentence on why a customer picks this one."),
    ("One dated catalyst", "In the next four quarters."),
    ("One kill condition", "The observable event that would mean you were wrong."),
], eyebrow="Your assignment")

k.closing(
    "The work is the same\nevery time.",
    [
        ("Six modules", "the repeatable sequence, in order, on any company"),
        ("One question", "is the price wrong, and why does anyone still disagree"),
        ("One sentence", "the thesis, and the condition that would end it"),
    ],
    eyebrow="Session 01 complete",
)


# ---------------------------------------------------------------- save
if __name__ == "__main__":
    stage = OUT + ".staging.pptx"
    k.prs.save(stage)
    if os.path.exists(OUT):
        os.remove(OUT)
    os.replace(stage, OUT)
    print("slides: %d" % len(k.prs.slides._sldIdLst))
    print("dark  : %d of %d budget" % (k.darks_used, k.dark_budget))
    print("saved : %s" % OUT)
