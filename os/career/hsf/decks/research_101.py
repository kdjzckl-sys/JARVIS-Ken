# -*- coding: utf-8 -*-
"""Hall Street Fund -- GBM 09/17/2026 -- "How to Research a Company".

First deck built on the WORKSHOP template (`workshop.py`). Six modules, matching the
session outline. Run:  py decks/research_101.py

Every Costco figure on slide 10 is pulled from the FY2025 Form 10-K (fiscal year ended
2025-08-31, CIK 0000909832) via SEC XBRL -- total revenue $275,235M, operating income
$10,383M, SG&A $24,966M, merchandise costs $239,886M; membership fees $5,323M and the
membership counts from the same filing's MD&A. Do not update these from memory; re-pull.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pptx.util import Inches
from pptx.enum.text import PP_ALIGN

from hsftheme import (
    NAVY_2, BLUE, BLUE_L, WHITE, INK, MUTED, MUTE_D, RULE, RULE_D, HAIR, WARN,
    W, H, M, CW, ASSET,
    txt, block, rect, hline, card, text_h, fit,
)
from workshop import Workshop

OUT = os.environ.get("HSF_OUT") or \
    r"C:\Users\lionelke\Downloads\HSF - How to Research a Company.pptx"

MODULES = [
    "Where to Start",
    "The Business Model",
    "Industry & Competition",
    "The Financials",
    "Where the Information Lives",
    "Catalysts, Risks & the Thesis",
]

wk = Workshop("How to Research a Company", modules=MODULES)


# ================================================================ 01 TITLE
wk.title_slide(
    eyebrow="Equity Research Fundamentals \u00b7 Session 01",
    headline="How to Research\na Company",
    sub="Six modules that take you from a ticker you have never heard of to a thesis "
        "you can defend in front of a room that wants to break it.",
    meta="SEPTEMBER 17, 2026        \u00b7        GENERAL BODY MEETING        \u00b7        "
         "STILLMAN SCHOOL OF BUSINESS",
)


# ================================================================ 02 THE FRAME
s = wk.slide()
wk.module = None
y = wk.header(s, "Why this session", "Research Is Not Reading. It Is Answering.", rail=False)
hline(s, M, 1.80, CW, RULE)

LW = 7.15
P1 = ("Most people \u201cresearch\u201d a company by reading about it until they feel "
      "informed. That produces a summary, and a summary is worth nothing \u2014 the "
      "market has already read it.")
P2 = ("Research is the work of answering one question: is this business worth more than "
      "the price says, and why does anyone still disagree with me? Everything in this "
      "session \u2014 the business model, the industry, the financials, the sources, the "
      "catalysts \u2014 exists to serve that one question. If a fact you find does not "
      "move that answer, you do not need it.")

h1 = text_h(P1, LW, 14.5, 1.5)
txt(s, M, 2.16, LW, h1 + 0.1, P1, size=14.5, color=INK, line=1.5)
h2 = text_h(P2, LW, 13, 1.52)
txt(s, M, 2.16 + h1 + 0.34, LW, h2 + 0.1, P2, size=13, color=MUTED, line=1.52)

wk.callout(s, M, 2.16 + h1 + h2 + 0.80, LW, "The standard here",
           "You are not graded on how much you found.\nYou are graded on whether the "
           "reasoning holds.", size=14)

RX = M + LW + 0.62
RW = CW - LW - 0.62
txt(s, RX, 2.16, RW, 0.24, "BY THE END OF TODAY YOU CAN", size=9, bold=True,
    color=BLUE, tracking=220)
OUTC = [
    ("Open a company cold", "Take a ticker you have never seen and know what it does."),
    ("Find the money", "Say where profit comes from, not where revenue comes from."),
    ("Pull the real numbers", "Reach the filing itself, not a headline about it."),
    ("Name the catalyst", "Point at a dated event that forces a re-price."),
    ("Write one sentence", "State the thesis, and what would prove you wrong."),
]
oy = 2.58
for i, (t, d) in enumerate(OUTC):
    dh = text_h(d, RW - 0.46, 9.8, 1.32)
    txt(s, RX, oy, 0.42, 0.22, "%02d" % (i + 1), size=9, bold=True, color=BLUE,
        tracking=100)
    txt(s, RX + 0.46, oy - 0.02, RW - 0.46, 0.26, t, size=12, bold=True, color=INK)
    txt(s, RX + 0.46, oy + 0.26, RW - 0.46, dh + 0.1, d, size=9.8, color=MUTED,
        line=1.32)
    oy += dh + 0.52
    if i < len(OUTC) - 1:
        hline(s, RX, oy - 0.26, RW, RULE)
wk.footer(s)


# ================================================================ 03 THE MAP
s = wk.slide()
y = wk.header(s, "Session map", "Six Modules, One Question", rail=False)
hline(s, M, 1.80, CW, RULE)

txt(s, M, 2.12, CW, 0.3,
    "Work them in order. Each one narrows the question the one before it opened.",
    size=12.5, color=MUTED)

MAP = [
    ("01", "Where to Start", "The five questions that open any company, and what you do "
                             "in the first sixty minutes."),
    ("02", "The Business Model", "How the money is actually made. Revenue is not profit "
                                 "and the difference is the whole job."),
    ("03", "Industry & Competition", "The market it fights in, who else is in it, and "
                                     "whether the advantage lasts."),
    ("04", "The Financials", "Eight numbers, five years, and how to read a trend instead "
                             "of a level."),
    ("05", "Where the Information Lives", "Filings, IR, transcripts, Bloomberg \u2014 "
                                          "and the sources that will embarrass you."),
    ("06", "Catalysts, Risks & the Thesis", "What forces a re-price, what breaks you, "
                                            "and the one sentence it all becomes."),
]
cw = (CW - 0.30 * 2) / 3
ch = 1.86
for i, (n, t, d) in enumerate(MAP):
    cx = M + (i % 3) * (cw + 0.30)
    cy = 2.62 + (i // 3) * (ch + 0.30)
    card(s, cx, cy, cw, ch)
    txt(s, cx + 0.30, cy + 0.32, 0.7, 0.22, n, size=10, bold=True, color=BLUE,
        tracking=120)
    txt(s, cx + 0.30, cy + 0.66, cw - 0.6, 0.36, t, size=15.5, bold=True, color=INK,
        line=1.12)
    txt(s, cx + 0.30, cy + 1.14, cw - 0.6, 0.62, d, size=10.2, color=MUTED, line=1.38)
wk.footer(s)


# ================================================================ DIVIDER 01
wk.divider(1, "Where to Start",
           "The mistake is starting with the stock. Start with the business \u2014 the "
           "stock is a claim on it, and you cannot value a claim you do not understand.",
           "If you cannot explain it to a roommate in two sentences, you are not done.")


# ================================================================ 04 THE SPINE
s = wk.slide()
y = wk.header(s, "Module 01 \u00b7 The opening move",
              "Five Questions That Open Any Company")

txt(s, M, 2.16, CW, 0.3,
    "In this order. Question five is the only one the market pays for — one through "
    "four are what make your answer to it credible.",
    size=12.5, color=MUTED)

SPINE = [
    ("What do they sell?", "In plain words, no jargon. A product, a service, a "
                           "subscription, a platform. If the company's own description "
                           "takes a paragraph, that is a finding."),
    ("Who pays, and why them?", "Name the actual customer and the actual alternative. "
                                "\u201cConsumers\u201d is not a customer. Why does that "
                                "buyer pick this over the next option?"),
    ("Does it make money?", "Revenue is not profit. Find operating income and find which "
                            "line of the business produces it. They are often not the "
                            "same line."),
    ("Can it keep making money?", "What stops a competitor from copying this next year? "
                                  "That answer is the moat, and most companies do not "
                                  "have one."),
    ("Is the price wrong?", "Only now does the stock enter. What does the current price "
                            "assume, and where do you disagree with that assumption?"),
]
sy = 2.60
for i, (q, d) in enumerate(SPINE):
    dh = text_h(d, CW - 4.85, 10.5, 1.36)
    rh = max(0.66, dh + 0.30)
    rect(s, M, sy, CW, rh, fill=WHITE, line=HAIR)
    rect(s, M, sy, 0.045, rh, fill=BLUE)
    txt(s, M + 0.34, sy + rh / 2 - 0.11, 0.5, 0.24, "%02d" % (i + 1), size=9.5,
        bold=True, color=BLUE, tracking=120)
    txt(s, M + 0.96, sy + rh / 2 - 0.145, 3.4, 0.32, q, size=14, bold=True, color=INK,
        line=1.14)
    txt(s, M + 4.50, sy + (rh - dh) / 2 - 0.02, CW - 4.85, dh + 0.1, d, size=10.5,
        color=MUTED, line=1.36)
    sy += rh + 0.12
wk.footer(s)


# ================================================================ 05 FIRST HOUR
s = wk.slide()
y = wk.header(s, "Module 01 \u00b7 Execution", "Your First Sixty Minutes")

txt(s, M, 2.16, CW, 0.3,
    "A repeatable opening sequence. Sixty minutes, in this order, on any company.",
    size=12.5, color=MUTED)

wk.steps(s, M, 2.62, CW, [
    ("10-K, Item 1\n10 min", "The company describing itself, under legal liability. "
                             "Read Item 1 (Business) and Item 1A (Risk Factors) headers "
                             "only."),
    ("Investor deck\n10 min", "The same story, told to persuade. What they choose to "
                              "brag about tells you what they think the stock trades "
                              "on."),
    ("Latest call\n20 min", "The transcript, not the press release. Skip to Q&A \u2014 "
                            "analysts ask the uncomfortable question you have not "
                            "thought of yet."),
    ("Three numbers\n10 min", "Revenue growth, operating margin, and the trend on each "
                              "over five years. Nothing else yet."),
    ("Write it down\n10 min", "Two sentences: what this company does, and where the "
                              "profit comes from. If you cannot, restart at step one."),
], h=1.94)

wk.callout(s, M, 4.86, CW, "The habit that separates people",
           "Read the Q&A before you read the prepared remarks. Management wrote one of "
           "them and only answered the other.", size=13.5)
wk.footer(s)


# ================================================================ DIVIDER 02
wk.divider(2, "The Business Model",
           "Every company will tell you its revenue. Far fewer will volunteer which part "
           "of the business the profit actually comes from \u2014 and that is the part "
           "you are buying.",
           "Follow the profit, not the headline.")


# ================================================================ 06 HOW MONEY IS MADE
s = wk.slide()
y = wk.header(s, "Module 02 \u00b7 The model", "How the Money Is Actually Made")

wk.formula(s, M, 2.14, CW,
           ["Revenue", "=", "Price", "\u00d7", "Volume"], h=0.98,
           note="Every revenue line decomposes into these two. Growth is one of them "
                "moving \u2014 knowing which one is most of the analysis.")

txt(s, M, 3.38, CW, 0.24, "THE FIVE MODELS YOU WILL MEET", size=9, bold=True,
    color=BLUE, tracking=220)

MODELS = [
    ("Transactional", "Sell a unit, book a sale.", "Retail, autos, restaurants",
     "Volume is visible; pricing power rarely is."),
    ("Recurring", "Sell access, bill on a clock.", "Software, memberships, telecom",
     "Retention is the whole business. Find churn."),
    ("Marketplace", "Sit between two sides, take a cut.", "Exchanges, payments, delivery",
     "Take rate \u00d7 volume. Both move; watch both."),
    ("Asset-based", "Own the thing, rent the capacity.", "Real estate, shipping, energy",
     "Utilization and the cycle set the earnings."),
    ("Interest spread", "Borrow cheap, lend dearer.", "Banks, insurers, lenders",
     "The margin is the rate gap; credit is the risk."),
]
mw = (CW - 0.26 * 4) / 5
iw = mw - 0.48
# Every band is measured off the LONGEST entry so the five cards stay on one baseline.
d_h = max(text_h(d, iw, 10, 1.34) for _, d, _, _ in MODELS)
e_h = max(text_h(ex.upper(), iw, 7.8, 1.3, bold=True, track=140)
          for _, _, ex, _ in MODELS)
n_h = max(text_h(n, iw, 9.3, 1.32) for _, _, _, n in MODELS)
CT, RY = 3.74, 3.74 + 0.24 + 0.30 + 0.06 + d_h + 0.20
c_h = (RY - CT) + 0.16 + e_h + 0.12 + n_h + 0.24
for i, (t, d, ex, note) in enumerate(MODELS):
    mx = M + i * (mw + 0.26)
    card(s, mx, CT, mw, c_h)
    txt(s, mx + 0.24, CT + 0.24, iw, 0.30, t, size=13, bold=True, color=INK, line=1.1)
    txt(s, mx + 0.24, CT + 0.60, iw, d_h + 0.1, d, size=10, color=MUTED, line=1.34)
    hline(s, mx + 0.24, RY, iw, RULE)
    txt(s, mx + 0.24, RY + 0.16, iw, e_h + 0.1, ex.upper(), size=7.8, bold=True,
        color=BLUE, tracking=140, line=1.3)
    txt(s, mx + 0.24, RY + 0.16 + e_h + 0.12, iw, n_h + 0.1, note, size=9.3,
        color=MUTED, line=1.32)

txt(s, M, 6.20, CW, 0.3,
    "Most real companies run two or three of these at once. Which one carries the profit "
    "is the question \u2014 and it is usually not the one carrying the revenue.",
    size=11.5, bold=True, color=INK)
wk.footer(s)


# ================================================================ 07 WORKED EXAMPLE
s = wk.slide()
y = wk.header(s, "Module 02 \u00b7 Worked example",
              "Costco: 1.9% of Revenue, 51% of Profit")

s.shapes.add_picture(os.path.join(ASSET, "costco_t.png"),
                     Inches(M), Inches(2.22), width=Inches(1.55))

txt(s, M + 1.92, 2.14, CW - 1.92, 0.86,
    "Read the top line and Costco is a $275 billion retailer running a 3.8% operating "
    "margin \u2014 a thin, unremarkable business. Read the profit and it is a "
    "subscription company that happens to own warehouses.",
    size=13, color=INK, line=1.48)

wk.statrow(s, M, 3.16, CW, [
    ("$275.2B", "Total revenue", "Net sales plus member fees"),
    ("$5.32B", "Membership fees", "1.9% of revenue, near-zero cost"),
    ("$10.38B", "Operating income", "A 3.8% margin on what it sells"),
    ("51%", "Fees as % of profit", "Half of operating income"),
    ("92.3%", "Renewal rate US/Can", "81.0M members, 145.2M cards"),
], vmax=26)

cb = wk.callout(s, M, 4.92, 7.7, "What this changes",
                "You are not underwriting grocery margins. "
                "You are underwriting renewal rates.", size=13.5)

RX = M + 7.7 + 0.5
RW = CW - 7.7 - 0.5
txt(s, RX, 5.06, RW, 0.24, "SO THE QUESTIONS BECOME", size=9, bold=True, color=BLUE,
    tracking=200)
wk.bullets(s, RX, 5.40, RW, [
    "Is the renewal rate holding, and what would move it?",
    "What happens to profit if they raise the fee?",
    "Are members growing faster than warehouses?",
], size=10.3, gap=0.13)

txt(s, M, cb + 0.14, CW, 0.24,
    "SOURCE: COSTCO WHOLESALE FORM 10-K, FISCAL YEAR ENDED AUGUST 31, 2025 \u00b7 "
    "CIK 0000909832 \u00b7 PULL IT YOURSELF BEFORE YOU CITE IT",
    size=7.6, bold=True, color=MUTED, tracking=150)
wk.footer(s)


# ================================================================ DIVIDER 03
wk.divider(3, "Industry & Competition",
           "A great company in a shrinking industry still loses. Size the pool before you "
           "judge the swimmer \u2014 then ask why this one keeps winning.",
           "Growth you can explain beats growth you can only observe.")


# ================================================================ 08 THE MARKET
s = wk.slide()
y = wk.header(s, "Module 03 \u00b7 The market", "Size the Pool Before the Swimmer")

LW = 6.85
txt(s, M, 2.16, LW, 0.24, "THREE QUESTIONS, IN ORDER", size=9, bold=True, color=BLUE,
    tracking=220)
MQ = [
    ("How big is the market?", "In dollars, this year, for the thing this company "
                               "actually sells \u2014 not the grand category its "
                               "investor deck claims. A deck that sizes a $2T \u201copportunity\u201d "
                               "is telling you it cannot size its own."),
    ("How fast is it growing?", "And is the company growing faster or slower than it? "
                                "Faster means share gain, and share gain needs a "
                                "reason. Slower means the story is already breaking."),
    ("Where does this one sit?", "Market share, and the direction of that share over "
                                 "three to five years. A stable number three is a "
                                 "different business from a shrinking number one."),
]
my = 2.52
for i, (q, d) in enumerate(MQ):
    dh = text_h(d, LW - 0.68, 10.3, 1.4)
    ch = 0.62 + dh + 0.28
    card(s, M, my, LW, ch)
    txt(s, M + 0.32, my + 0.28, 0.5, 0.22, "%02d" % (i + 1), size=9.5, bold=True,
        color=BLUE, tracking=120)
    txt(s, M + 0.92, my + 0.24, LW - 1.2, 0.30, q, size=13.5, bold=True, color=INK)
    txt(s, M + 0.32, my + 0.66, LW - 0.68, dh + 0.1, d, size=10.3, color=MUTED,
        line=1.4)
    my += ch + 0.16

RX = M + LW + 0.58
RW = CW - LW - 0.58
txt(s, RX, 2.16, RW, 0.24, "MAP THE FIELD", size=9, bold=True, color=BLUE, tracking=220)
txt(s, RX, 2.50, RW, 0.56,
    "Name them. A competitor set you cannot list is a thesis you cannot defend.",
    size=11, color=MUTED, line=1.42)
FIELD = [
    ("Direct rivals", "Same product, same buyer. Who is taking share, from whom?"),
    ("Substitutes", "Different product, same job. Usually where the real threat is."),
    ("Suppliers", "Who they must buy from. One supplier means no pricing power."),
    ("Buyers", "How concentrated. Three customers at 60% of revenue is a risk, not a "
               "relationship."),
    ("New entrants", "What it costs to start competing. If it is cheap, margins go."),
]
fy = 3.28
for t, d in FIELD:
    dh = text_h(d, RW - 0.34, 9.8, 1.36)
    txt(s, RX, fy, 0.24, 0.22, u"\u2014", size=10.5, color=BLUE)
    txt(s, RX + 0.30, fy - 0.01, RW - 0.34, 0.26, t, size=11.5, bold=True, color=INK)
    txt(s, RX + 0.30, fy + 0.28, RW - 0.34, dh + 0.1, d, size=9.8, color=MUTED,
        line=1.36)
    fy += dh + 0.46
wk.footer(s)


# ================================================================ 09 THE MOAT
s = wk.slide()
y = wk.header(s, "Module 03 \u00b7 Durability", "Why Does This Keep Working?")

txt(s, M, 2.16, CW, 0.3,
    "High returns attract competition. If a company earns them year after year, something "
    "is stopping the copy \u2014 name it, or assume the returns fade.",
    size=12.5, color=MUTED, line=1.42)

MOATS = [
    ("Scale", "Cost per unit falls with size, so the biggest player can price where "
              "others cannot follow.", "Costco, UPS, TSMC"),
    ("Switching costs", "Leaving is expensive, disruptive, or risky \u2014 so customers "
                        "stay past the point of preference.", "Core banking, ERP, EMR"),
    ("Network effects", "Each user makes the product better for the next one, so the "
                        "lead compounds instead of decaying.", "Exchanges, marketplaces"),
    ("Brand", "The buyer pays more for the same physical thing, and does it "
              "repeatedly.", "Luxury, spirits, consumer staples"),
    ("Regulatory / IP", "A license, a patent, or an approval legally excludes the "
                        "competitor for a defined period.", "Pharma, utilities, rails"),
]
mw = (CW - 0.26 * 4) / 5
for i, (t, d, ex) in enumerate(MOATS):
    mx = M + i * (mw + 0.26)
    card(s, mx, 2.94, mw, 2.14)
    txt(s, mx + 0.24, 3.18, mw - 0.48, 0.30, t, size=13, bold=True, color=INK, line=1.1)
    txt(s, mx + 0.24, 3.56, mw - 0.48, 1.0, d, size=10, color=MUTED, line=1.36)
    hline(s, mx + 0.24, 4.66, mw - 0.48, RULE)
    txt(s, mx + 0.24, 4.80, mw - 0.48, 0.24, ex.upper(), size=7.8, bold=True, color=BLUE,
        tracking=140, line=1.3)

wk.callout(s, M, 5.32, 7.7, "The test that keeps you honest",
           "Write the sentence a well-funded competitor would have to say to take this "
           "business. If it is easy to write, there is no moat.", size=13)

RX = M + 7.7 + 0.5
RW = CW - 7.7 - 0.5
txt(s, RX, 5.32, RW, 0.24, "EVIDENCE, NOT ADJECTIVES", size=9, bold=True, color=BLUE,
    tracking=200)
wk.bullets(s, RX, 5.66, RW, [
    "Gross margin holding or rising over five years",
    "Pricing raised without losing volume",
    "Share stable or growing against a named rival",
], size=10.3, gap=0.13)
wk.footer(s)


# ================================================================ DIVIDER 04
wk.divider(4, "The Financials",
           "You do not need to build a model today. You need to read five years of three "
           "statements and notice what changed \u2014 and then find out why.",
           "A level tells you where they are. A trend tells you where they are going.")


# ================================================================ 10 THREE STATEMENTS
s = wk.slide()
y = wk.header(s, "Module 04 \u00b7 The statements", "Three Statements, Three Questions")

wk.steps(s, M, 2.18, CW, [
    ("Income Statement\nDid they make money?", "Revenue down to net income over a period. "
                                               "Shows profitability and its direction. It "
                                               "is also the most manageable of the three "
                                               "\u2014 which is exactly why you do not "
                                               "stop here."),
    ("Balance Sheet\nWhat do they own and owe?", "Assets, liabilities and equity at one "
                                                 "instant. Debt lives here, and debt is "
                                                 "what turns a bad year into a "
                                                 "permanent loss."),
    ("Cash Flow\nDid the money show up?", "Cash actually in and out. Net income is an "
                                          "opinion; operating cash flow is closer to a "
                                          "fact. When the two separate, go find out why."),
], h=2.34)

cb14 = wk.callout(s, M, 4.76, CW, "The single most useful check a beginner can run",
                  "Compare five years of net income against five years of operating cash "
                  "flow. If profit keeps rising and cash does not, you have found your "
                  "question.", size=13.5)

txt(s, M, cb14 + 0.20, CW, 0.3,
    "All three come from the same filing. You are looking for the places they disagree.",
    size=11.5, color=MUTED)
wk.footer(s)


# ================================================================ 11 EIGHT NUMBERS
s = wk.slide()
y = wk.header(s, "Module 04 \u00b7 The pull", "The Eight Numbers You Pull First")

txt(s, W - M - 1.34 - 5.4, 0.66, 5.4, 0.24,
    "FIVE YEARS OF EACH, TYPED BY YOU, FROM THE FILINGS",
    size=8.5, bold=True, color=MUTED, align=PP_ALIGN.RIGHT, tracking=140)

wk.matrix(s, M, 2.18, CW,
          [("Number", 1.35), ("What it tells you", 1.95), ("The red flag", 1.80)],
          [
              [("Revenue growth", "income statement, top line"),
               "Whether the business is getting bigger, and how fast.",
               "Growth slowing while the story stays the same."],
              [("Gross margin", "(revenue \u2212 cost of sales) / revenue"),
               "Pricing power and input costs, in one number.",
               "A steady decline. It rarely reverses on its own."],
              [("Operating margin", "operating income / revenue"),
               "What is left after actually running the business.",
               "Margin bought by cutting R&D or marketing."],
              [("Free cash flow", "operating cash flow \u2212 capex"),
               "Cash the owners could actually take out.",
               "Negative for years, with no explanation you believe."],
              [("Return on capital", "after-tax operating profit / capital"),
               "Whether growth is worth funding at all.",
               "Below the cost of capital: growth destroys value."],
              [("Net debt / EBITDA", "balance sheet and income statement"),
               "Room before one bad year becomes permanent.",
               "Rising into a downturn, or near a covenant."],
              [("Share count", "cover of the 10-Q, diluted"),
               "Whether your slice is growing or shrinking.",
               "Creeping up yearly. You are being diluted."],
              [("Guidance vs. actual", "prior calls against results"),
               "Whether management can forecast its own business.",
               "A pattern of missing, then re-basing the target."],
          ], head=0.36, pad=0.165, key=10.6, body=9.6, sub=8.3)
wk.footer(s)


# ================================================================ 12 TRENDS
s = wk.slide()
y = wk.header(s, "Module 04 \u00b7 Interpretation", "Read the Trend, Not the Number")

LW = 6.85
TREND = [
    ("Direction before level", "A 12% margin rising from 8% and a 12% margin falling "
                               "from 20% are opposite businesses wearing the same "
                               "number."),
    ("Find the break", "Pick the year the line changed and go read that year's filings "
                       "and calls. The explanation is almost always there, in "
                       "management's own words."),
    ("Compare like to like", "Against its own history first, then against the two "
                             "closest competitors. Cross-industry margin comparisons "
                             "are noise."),
    ("Normalize the weird year", "A pandemic, an acquisition, a one-time charge. Say out "
                                 "loud what you are adjusting and why \u2014 then keep "
                                 "the unadjusted number visible."),
]
ty = 2.14
for i, (t, d) in enumerate(TREND):
    dh = text_h(d, LW - 0.64, 10.2, 1.38)
    ch = 0.48 + dh + 0.20
    card(s, M, ty, LW, ch)
    txt(s, M + 0.32, ty + 0.22, LW - 0.64, 0.28, t, size=13, bold=True, color=INK)
    txt(s, M + 0.32, ty + 0.54, LW - 0.64, dh + 0.1, d, size=10.2, color=MUTED,
        line=1.38)
    ty += ch + 0.115

RX = M + LW + 0.58
RW = CW - LW - 0.58
txt(s, RX, 2.16, RW, 0.24, "QUESTIONS A TREND ANSWERS", size=9, bold=True, color=BLUE,
    tracking=200)
wk.bullets(s, RX, 2.52, RW, [
    "Is this a good business having a bad year, or a bad business having a good one?",
    "Did margins fall because of the industry, or because of this company?",
    "Is growth coming from price, volume, or an acquisition \u2014 and which of those "
    "repeats next year?",
    "Has anything management promised three years ago actually arrived?",
], size=10.5, gap=0.16)

wk.callout(s, RX, 5.14, RW, "",
           "Every number you write down should come with a sentence explaining why it "
           "moved. A number without a why is trivia.", size=12)
wk.footer(s)


# ================================================================ DIVIDER 05
wk.divider(5, "Where the Information Lives",
           "Almost everything you need is free, public, and written by the company under "
           "legal liability. The skill is knowing which document answers which question.",
           "Go to the filing. Always go to the filing.")


# ================================================================ 13 SOURCE HIERARCHY
s = wk.slide()
y = wk.header(s, "Module 05 \u00b7 The hierarchy", "Where to Look, in Order")

wk.matrix(s, M, 2.18, CW,
          [("Source", 1.30), ("Best for", 1.95), ("Watch out", 1.85)],
          [
              [("10-K", "annual report, filed with the SEC"),
               "The business explained by the company, under liability.",
               "Long. Read Item 1, 1A and 7, plus the segment note."],
              [("10-Q", "quarterly update, same form"),
               "What changed in the last three months.",
               "Unaudited, and seasonal businesses look strange."],
              [("8-K", "material event, filed within days"),
               "Acquisitions, CEO changes, guidance cuts: the surprises.",
               "You have to be watching. Nothing tells you one landed."],
              [("Proxy (DEF 14A)", "annual shareholder-meeting filing"),
               "How management is paid, so what they optimize for.",
               "The most under-read document in the whole stack."],
              [("Earnings call", "transcript of the quarterly call"),
               "The Q&A, where analysts ask what management avoided.",
               "Prepared remarks are marketing. Start at the Q&A."],
              [("Investor relations", "the company's own deck and site"),
               "The cleanest version of the story management sells.",
               "It is a sales document. Verify every figure in the filing."],
              [("Bloomberg", "the terminal in the Stillman lab"),
               "Comparables, estimates, ownership, supply chain, fast.",
               "Consensus is a starting point, never a view. Do not adopt it."],
              [("Sell-side research", "bank analyst notes"),
               "Framing, vocabulary, and the questions being asked.",
               "Read the reasoning, ignore the rating. Never borrow a conclusion."],
          ], head=0.36, pad=0.165, key=10.6, body=9.6, sub=8.3)
wk.footer(s)


# ================================================================ 14 THE TOOLKIT
s = wk.slide()
y = wk.header(s, "Module 05 \u00b7 The toolkit", "Bloomberg, and the Free Stack")

LW = 6.30
card(s, M, 2.16, LW, 4.06)
txt(s, M + 0.34, 2.46, LW - 0.68, 0.30, "ON THE TERMINAL", size=9, bold=True,
    color=BLUE, tracking=220)
txt(s, M + 0.34, 2.76, LW - 0.68, 0.46,
    "Type the ticker, hit <EQUITY>, then the function. These eight cover most of a "
    "first pass.",
    size=10.3, color=MUTED, line=1.36)
FUNCS = [
    ("DES", "Company description, business summary and segments"),
    ("FA", "Financial analysis \u2014 the statements, five years, side by side"),
    ("CN", "News, filtered to the company"),
    ("RV", "Relative value \u2014 the comparable-company table"),
    ("ANR", "Analyst recommendations and price-target distribution"),
    ("EE", "Earnings estimates and the history of beats and misses"),
    ("GP", "Price graph, for finding the year something broke"),
    ("SPLC", "Supply chain \u2014 who they buy from and sell to"),
]
fy = 3.34
for f, d in FUNCS:
    rect(s, M + 0.34, fy - 0.01, 0.72, 0.25, fill=BLUE)
    txt(s, M + 0.34, fy + 0.025, 0.72, 0.22, f, size=9, bold=True, color=WHITE,
        align=PP_ALIGN.CENTER, tracking=60)
    txt(s, M + 1.22, fy, LW - 1.56, 0.26, d, size=10.2, color=MUTED)
    fy += 0.305

RX = M + LW + 0.52
RW = CW - LW - 0.52
card(s, RX, 2.16, RW, 4.06)
txt(s, RX + 0.34, 2.46, RW - 0.68, 0.30, "FREE, AND OFTEN BETTER", size=9, bold=True,
    color=BLUE, tracking=220)
txt(s, RX + 0.34, 2.76, RW - 0.68, 0.46,
    "No terminal, no excuse. The primary sources are public and the terminal is mostly a "
    "faster way to reach them.",
    size=10.3, color=MUTED, line=1.36)
FREE = [
    ("SEC EDGAR full-text search", "efts.sec.gov. Search a phrase across every filing "
                                   "ever made, and find who else says it."),
    ("Company IR site", "Decks, transcripts, the filing archive, and the next "
                        "earnings date."),
    ("FRED (St. Louis Fed)", "The macro series under an industry: rates, housing "
                             "starts, freight, employment."),
    ("The 10-K itself", "Free on EDGAR the day it is filed \u2014 the same document a "
                        "portfolio manager reads."),
]
fy2 = 3.34
for t, d in FREE:
    dh = text_h(d, RW - 1.0, 10.0, 1.36)
    txt(s, RX + 0.34, fy2, 0.24, 0.22, u"\u2014", size=10.5, color=BLUE)
    txt(s, RX + 0.62, fy2 - 0.015, RW - 0.96, 0.26, t, size=11.5, bold=True, color=INK)
    txt(s, RX + 0.62, fy2 + 0.27, RW - 1.0, dh + 0.1, d, size=10.0, color=MUTED,
        line=1.36)
    fy2 += dh + 0.40

txt(s, M, 6.36, CW, 0.32,
    "Every number in your deck needs a source you personally opened. "
    "\u201cI saw it on a screener\u201d is how a pitch dies in the first question.",
    size=12.5, bold=True, color=INK)
wk.footer(s)


# ================================================================ DIVIDER 06
wk.divider(6, "Catalysts, Risks & the Thesis",
           "Being right is not enough. Something has to happen that makes the market agree "
           "with you \u2014 and you have to say in advance what would prove you wrong.",
           "A thesis without a kill condition is a hope.")


# ================================================================ 15 CATALYSTS
s = wk.slide()
y = wk.header(s, "Module 06 \u00b7 Catalysts", "What Forces the Market to Re-Price")

txt(s, M, 2.16, CW, 0.3,
    "A catalyst is a dated event that makes other people change their minds. Undervalued "
    "with no catalyst can stay undervalued for years.",
    size=12.5, color=MUTED, line=1.42)

CATS = [
    ("Earnings", "The next print, and the one after. The most common catalyst and the "
                 "easiest to date."),
    ("Product or capacity", "A launch, an approval, a plant opening \u2014 something that "
                            "changes what the company can sell."),
    ("Capital allocation", "A buyback, a dividend, a spin-off, a debt paydown. "
                           "Management choosing to show its hand."),
    ("Industry or macro", "A rate decision, a regulatory ruling, a cycle turning. "
                          "Outside the company, inside the thesis."),
    ("Management change", "New leadership, new strategy \u2014 or the same strategy "
                          "finally being abandoned."),
]
cw = (CW - 0.26 * 4) / 5
for i, (t, d) in enumerate(CATS):
    cx = M + i * (cw + 0.26)
    card(s, cx, 2.94, cw, 1.72)
    txt(s, cx + 0.24, 3.18, cw - 0.48, 0.32, t, size=12.5, bold=True, color=INK,
        line=1.12)
    txt(s, cx + 0.24, 3.68, cw - 0.48, 0.82, d, size=9.9, color=MUTED, line=1.36)

txt(s, M, 4.92, CW, 0.24, "THE THREE-PART TEST \u2014 A CATALYST HAS TO PASS ALL THREE",
    size=9, bold=True, color=BLUE, tracking=200)
TEST = [
    ("Dated", "You can name the quarter it happens in. \u201cEventually\u201d is not a "
              "catalyst."),
    ("Material", "It moves earnings or the multiple enough to matter. Most news does "
                 "neither."),
    ("Not priced in", "The market has not already assumed it. If everyone expects it, "
                      "you are paying for it."),
]
tw = (CW - 0.30 * 2) / 3
for i, (t, d) in enumerate(TEST):
    tx = M + i * (tw + 0.30)
    rect(s, tx, 5.28, tw, 0.94, fill=WHITE, line=HAIR)
    rect(s, tx, 5.28, 0.045, 0.94, fill=BLUE)
    txt(s, tx + 0.30, 5.46, tw - 0.6, 0.26, t, size=12.5, bold=True, color=INK)
    txt(s, tx + 0.30, 5.76, tw - 0.6, 0.38, d, size=9.8, color=MUTED, line=1.34)
wk.footer(s)


# ================================================================ 16 RISK
s = wk.slide()
y = wk.header(s, "Module 06 \u00b7 Risk", "Write the Bear Case Yourself")

txt(s, M, 2.16, CW, 0.3,
    "Someone in the room will make this argument. Better that it is you, before they do, "
    "with the evidence already gathered.",
    size=12.5, color=MUTED, line=1.42)

LW = 6.85
txt(s, M, 2.72, LW, 0.24, "WHERE RISK ACTUALLY LIVES", size=9, bold=True, color=BLUE,
    tracking=220)
RISKS = [
    ("Business", "The moat erodes, a key customer leaves, the product is displaced."),
    ("Financial", "Debt comes due into a weak year, or the cash flow will not cover it."),
    ("Industry", "The whole pool shrinks, or the cycle turns against everyone in it."),
    ("Regulatory / legal", "A rule, a ruling, or a lawsuit changes what is allowed."),
    ("Management", "Capital allocated badly, incentives pointed at the wrong metric."),
    ("Valuation", "You are right about the business and still lose, because the price "
                  "already assumed it."),
]
ry = 3.08
for t, d in RISKS:
    dh = text_h(d, LW - 2.30, 10.3, 1.36)
    txt(s, M, ry, 2.0, 0.26, t, size=11.5, bold=True, color=INK)
    txt(s, M + 2.30, ry, LW - 2.30, dh + 0.1, d, size=10.3, color=MUTED, line=1.36)
    ry += max(dh, 0.26) + 0.26
    hline(s, M, ry - 0.13, LW, RULE)

RX = M + LW + 0.58
RW = CW - LW - 0.58
rect(s, RX, 2.72, RW, 2.72, fill=WHITE, line=HAIR)
rect(s, RX, 2.72, RW, 0.045, fill=WARN)
txt(s, RX + 0.34, 3.02, RW - 0.68, 0.30, "THE KILL CONDITION", size=10.5, bold=True,
    color=WARN, tracking=180)
txt(s, RX + 0.34, 3.42, RW - 0.68, 1.1,
    "One sentence, written before you pitch, naming the specific observable event that "
    "means you were wrong and should exit.",
    size=11.5, color=INK, line=1.44)
hline(s, RX + 0.34, 4.42, RW - 0.68, RULE)
txt(s, RX + 0.34, 4.58, RW - 0.68, 0.24, "FOR EXAMPLE", size=8.5, bold=True, color=MUTED,
    tracking=180)
txt(s, RX + 0.34, 4.86, RW - 0.68, 0.5,
    "\u201cTwo consecutive quarters of renewal rate below 90% and I am out.\u201d",
    size=11.5, bold=True, italic=True, color=INK, line=1.38)

wk.callout(s, RX, 5.62, RW, "",
           "A risk section that lists everything ranks nothing. Name the two that would "
           "actually break the thesis.", size=11.5)
wk.footer(s)


# ================================================================ 17 THE THESIS
s = wk.slide()
y = wk.header(s, "Module 06 \u00b7 The output", "It All Becomes One Sentence")

THESIS = ("I recommend [BUY / SELL] on [COMPANY] because [what I believe about the "
          "business that the price does not], which the market is missing because [why "
          "the disagreement exists], and I will know I am wrong if [the kill condition].")
tiw = CW - 0.84
th = text_h(THESIS, tiw, 14.5, 1.40, bold=True)
tbox = 0.26 + 0.22 + 0.10 + th + 0.26
rect(s, M, 2.16, CW, tbox, fill=WHITE, line=HAIR)
rect(s, M, 2.16, 0.055, tbox, fill=BLUE)
txt(s, M + 0.42, 2.44, tiw, 0.24, "THE THESIS TEMPLATE", size=9, bold=True,
    color=BLUE, tracking=220)
txt(s, M + 0.42, 2.74, tiw, th + 0.1, THESIS, size=14.5, bold=True, color=INK,
    line=1.40)

PY = 2.16 + tbox + 0.26
txt(s, M, PY, CW, 0.24, "THE FOUR PARTS, AND WHAT EACH ONE HAS TO DO", size=9,
    bold=True, color=BLUE, tracking=200)
PARTS = [
    ("The call", "Direction and conviction. Not \u201cinteresting\u201d \u2014 buy or "
                 "sell, and how much."),
    ("The variant view", "Where you differ from consensus. If you agree with everyone, "
                         "there is no trade."),
    ("Why it exists", "Why the market is wrong \u2014 neglect, time horizon, a misread "
                      "number. Without it you are probably the one who is wrong."),
    ("The kill condition", "What would end the position. Written first, so it is honest."),
]
pw = (CW - 0.28 * 3) / 4
piw = pw - 0.52
pd_h = max(text_h(d, piw, 9.9, 1.36) for _, d in PARTS)
p_h = 0.20 + 0.22 + 0.04 + 0.28 + 0.06 + pd_h + 0.20
PCY = PY + 0.30
for i, (t, d) in enumerate(PARTS):
    px = M + i * (pw + 0.28)
    card(s, px, PCY, pw, p_h)
    txt(s, px + 0.26, PCY + 0.20, 0.6, 0.22, "%02d" % (i + 1), size=9.5, bold=True,
        color=BLUE, tracking=120)
    txt(s, px + 0.26, PCY + 0.46, piw, 0.30, t, size=13, bold=True, color=INK, line=1.1)
    txt(s, px + 0.26, PCY + 0.80, piw, pd_h + 0.1, d, size=9.9, color=MUTED, line=1.36)

txt(s, M, PCY + p_h + 0.18, CW, 0.3,
    "Everything else \u2014 the model, the comps, the slides \u2014 exists to make this "
    "sentence believable.",
    size=12, bold=True, color=INK)
wk.footer(s)


# ================================================================ 18 FAILURE MODES
s = wk.slide()
y = wk.header(s, "Module 06 \u00b7 Standards", "How Student Research Usually Dies")

txt(s, M, 2.16, CW, 0.3,
    "Five failures account for most of it. All five are avoidable before you present.",
    size=12.5, color=MUTED)

wk.dodont(s, M, 2.64, CW,
          ("What good looks like", [
              "A thesis stated in one sentence, on the first slide, before any evidence.",
              "Every number traced to a filing you opened yourself, cited by form and "
              "fiscal year.",
              "A bear case you wrote, ranked, with the two risks that actually matter "
              "named.",
              "A dated catalyst \u2014 you can say which quarter it lands in.",
              "A kill condition that would genuinely make you exit the position.",
          ]),
          ("How it dies", [
              "Forty slides of company background and no recommendation until slide "
              "thirty-nine.",
              "A number nobody can source, which one question exposes and which taints "
              "every other number.",
              "A risk slide listing nine generic risks, ranked by nothing, believed by "
              "no one.",
              "\u201cUndervalued\u201d with no event that would ever make anyone else "
              "notice.",
              "No condition under which you would change your mind \u2014 which means "
              "it is not analysis.",
          ]))
wk.footer(s)


# ================================================================ 19 ASSIGNMENT
s = wk.slide()
wk.module = None
y = wk.header(s, "Before the next meeting", "Do It Once, On a Real Company", rail=False)
hline(s, M, 1.80, CW, RULE)

LW = 7.30
INTRO = ("Pick one company you already use something from \u2014 a store you shop at, "
         "an app on your phone, the bank that holds your account. Familiarity is an "
         "unfair advantage; use it on your first one.")
intro_h = text_h(INTRO, LW, 13, 1.48)
txt(s, M, 2.16, LW, intro_h + 0.1, INTRO, size=13, color=INK, line=1.48)

wk.workbook(s, M, 2.16 + intro_h + 0.42, LW, "The one-page assignment", [
    "Two sentences: what the company does, and where the profit comes from.",
    "Five years of revenue growth and operating margin, typed by you, from the filings.",
    "One competitor named, and one sentence on why a customer picks this one instead.",
    "One dated catalyst in the next four quarters.",
    "One kill condition \u2014 the observable event that would mean you were wrong.",
])

RX = M + LW + 0.52
RW = CW - LW - 0.52
riw = RW - 0.68
HOOK = ("Open one 10-K this week and read Item 1. That single habit puts you ahead of "
        "most people who say they follow markets.")
hook_h = text_h(HOOK, riw, 13, 1.44, bold=True)
card(s, RX, 2.16, RW, 4.30)
txt(s, RX + 0.34, 2.46, riw, 0.24, "IF YOU DO NOTHING ELSE", size=9, bold=True,
    color=BLUE, tracking=220)
txt(s, RX + 0.34, 2.80, riw, hook_h + 0.1, HOOK, size=13, bold=True, color=INK,
    line=1.44)
ry = 2.80 + hook_h + 0.30
hline(s, RX + 0.34, ry, riw, RULE)
txt(s, RX + 0.34, ry + 0.20, riw, 0.24, "WHERE TO BRING QUESTIONS", size=9, bold=True,
    color=BLUE, tracking=200)
wk.bullets(s, RX + 0.34, ry + 0.54, riw, [
    "Your sector meeting \u2014 your Senior Analyst has done this on a real name.",
    "The next GBM, where we take one company apart together.",
    "The Stillman trading lab, for anything that needs the terminal.",
], size=10.3, gap=0.14)
wk.footer(s)


# ================================================================ 20 CLOSER
wk.closer(
    eyebrow="Session 01 complete",
    headline="The work is the same\nevery time.",
    sub="Understand the business. Find the profit. Size the field. Read the trend. Go to "
        "the filing. Name the catalyst. Write the sentence. Do it once and the second "
        "company takes half as long.",
    lines=[
        ("Six modules", "the repeatable sequence, in order, on any company"),
        ("One question", "is the price wrong, and why does anyone still disagree"),
        ("One sentence", "the thesis, and the condition that would end it"),
    ],
)


# ================================================================ SAVE
if __name__ == "__main__":
    stage = OUT + ".staging.pptx"
    wk.prs.save(stage)
    if os.path.exists(OUT):
        os.remove(OUT)
    os.replace(stage, OUT)
    print("slides: %d" % len(wk.prs.slides._sldIdLst))
    print("saved : %s" % OUT)
