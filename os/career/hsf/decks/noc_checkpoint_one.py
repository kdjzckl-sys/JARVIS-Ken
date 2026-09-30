# -*- coding: utf-8 -*-
"""Northrop Grumman (NOC) -- first-review deck, on the Pitchbook template.

Covers the six first-review items: why this company, what it does, the industry, the
early bull/bear view, where we differ from the market, and who owns what. Written for
the room, not for the program: plain-English titles, no program admin on the slides.
Placeholders use banker drafting convention ([•] and short bracketed prompts); what to
write in each one lives in the notes page.

Every filled-in number traces to a filing:
  FY2025 Form 10-K (CIK 1133421): sales $42.0B, operating margin 10.9%, FCF $3.3B,
    segment sales AS $12,992M / DS $8,002M / MS $12,506M / SS $10,771M
  Q2 2026 earnings release, Form 8-K filed Jul 21, 2026: sales $10,876M (+5%), operating
    margin 10.1%, backlog $104.7B, Q2 net awards $20.0B, segment Q2 margins
    AS 10.3% / DS 7.5% / MS 15.4% / SS 8.6%, FY26 guide sales $43.75-44.25B and
    MTM-adj EPS $28.60-29.10, unfavorable adjustments $68M SiAW and $91M GEM 63XL.
Re-pull before reuse; do not update from memory.

Photos (assets/noc/), license checked on Wikimedia Commons 2026-09-30:
  webb_clean.jpg   p2  Webb in Northrop's Redondo Beach cleanroom. NASA/Chris Gunn, CC BY 4.0
                       commons.wikimedia.org/wiki/File:Webb_in_the_Northrop_Grumman_cleanroom_(Webb_Northrop_Grumman_b).tiff
  b21_hangar.jpg   p3  B-21 unveiling, Plant 42. USAF / SSgt Jeremy Mosier, public domain
                       dvidshub.net/image/7538113/b-21-raider-unveiling
  hawkeye.jpg      p3  E-2C Hawkeyes, VAW-115. U.S. Navy (070215-N-2604L-024), public domain
  sentinel.png     p3  LGM-35A Sentinel concept rendering. USAF, public domain
                       af.mil/News/Photos/igphoto/2002970555/mediaid/5913916/
  cygnus.jpg       p3  Cygnus NG-21 reboosting the ISS, Aug 2024. NASA/JSC, public domain
                       images.nasa.gov/details/iss071e523780
  b21_refuel.jpg   p5  B-21 refueling from a KC-135, Apr 2026. USAF, public domain
                       af.mil/News/Photos/igphoto/2003912936/mediaid/9985630/
Photos appear on 3 of 7 pages, above the corpus's 1%: Kenneth asked for more of the
company on the page. They stay contained, captioned and credited (pitchbook.figure).

Build:  py decks/noc_checkpoint_one.py   then   py audit.py "<out>"
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pitchbook import Pitchbook, BODY_Y
from hsftheme import M, CW, ASSET

OUT = os.environ.get("HSF_OUT", r"C:\Users\lionelke\Downloads\NOC_First_Review.pptx")
IMG = lambda f: os.path.join(ASSET, "noc", f)
TBD = "[\u2022]"

pb = Pitchbook("Northrop Grumman Corporation",
               footer="Hall Street Fund Equity Research | Northrop Grumman (NYSE: NOC)")

# 1 ------------------------------------------------------------------ cover
pb.cover("Northrop Grumman Corporation (NYSE: NOC)",
         "Company, Industry and Early Thesis",
         "Hall Street Fund Equity Research\n"
         "Kenneth, Hunter, Ryan, Edgar and Daniel\n"
         "October 2026", draft="")
pb.notes("Open with one sentence on what Northrop is and why we picked it, then walk the six "
         "pages in order.\n\nPresenter: [name].")

# 2 ------------------------------------------------------------------ why NOC
s = pb.page("Why Northrop Grumman", "Why we chose Northrop over the other companies we looked at")
L, R = 6.35, CW - 6.35 - 0.25
xr = M + L + 0.25
y = pb.exhibit(s, M, BODY_Y, L, 2.4, "Our Reasoning")
FW = 2.45
pb.bullets(s, M, y, L - FW - 0.25, [
    "[Write one paragraph: what drew us to Northrop, why now, and why it beat the "
    "companies below.]"], size=12)
pb.figure(s, M + L - FW, y + 0.02, FW, 1.45, IMG("webb_clean.jpg"),
          "Webb telescope at Northrop, Redondo Beach",
          "Photo: NASA/Chris Gunn (CC BY 4.0)")
y = pb.exhibit(s, M, BODY_Y + 2.58, L, 2.25, "Other Companies We Considered")
pb.table(s, M, y, L, ["Company", "Ticker", "Why We Passed"],
         [["[Company]", TBD, "[One line]"]] * 4, widths=[1.9, 0.8, L - 2.7],
         align=["l", "l", "l"], row_h=0.34, size=10.5)
y = pb.exhibit(s, xr, BODY_Y, R, 4.83, "Northrop at a Glance")
pb.table(s, xr, y, R, ["Fact", "Detail"], [
    ["Ticker", "NYSE: NOC"],
    ["Headquarters", "Falls Church, Virginia"],
    ["Business segments", "Aeronautics, Defense, Mission, Space"],
    ["2025 sales", "$42.0B"],
    ["2025 operating margin", "10.9%"],
    ["2025 free cash flow", "$3.3B"],
    ["Backlog (orders not yet delivered)", "$104.7B"],
    ["2026 sales outlook", "$43.75B to $44.25B"],
    ["Share price (as of " + TBD + ")", TBD],
    ["Market value", TBD],
], widths=[2.55, R - 2.55], align=["l", "l"], row_h=0.36, size=10.5)
pb.source(s, "Source: Northrop Grumman 2025 annual report (Form 10-K); Q2 2026 earnings release (July 21, 2026). "
             "Backlog as of June 30, 2026.")
pb.notes("FILL IN the paragraph (4 to 5 sentences) and three or four companies we passed on, one "
         "line each. Natural comparisons: Lockheed Martin (LMT), General Dynamics (GD), RTX, "
         "L3Harris (LHX).\n\nOne honest reason to pick Northrop: a record $104.7B backlog while the "
         "stock sold off on Q2 margins. Update the share price the day we present; the last quote "
         "we pulled was $523.82 on Sep 2, 2026.")

# 3 ------------------------------------------------------------------ the business
s = pb.page("What Northrop Does", "The business in plain English, and where the money comes from")
L = 5.6; R = CW - L - 0.25; xr = M + L + 0.25
y = pb.exhibit(s, M, BODY_Y, L, 2.75, "The Business")
pb.bullets(s, M, y, L, [
    ("What it does:", "[Three to four sentences a non-finance friend would follow.]"),
    ("Who pays:", "[Main customers and their share of sales.]"),
    ("How it gets paid:", "[Contract types and how long programs run.]"),
], size=11.5, gap=9)
y = pb.exhibit(s, xr, BODY_Y, R, 2.75, "Sales by Segment", units="($ in billions)")
pb.table(s, xr, y, R,
         ["Segment", "2025 Sales", "Share of Sales", "Q2 2026 Margin"], [
    ["Aeronautics Systems", "$13.0", "29%", "10.3%"],
    ["Defense Systems", "8.0", "18%", "7.5%"],
    ["Mission Systems", "12.5", "28%", "15.4%"],
    ["Space Systems", "10.8", "24%", "8.6%"],
    ["Sales between segments", "(2.3)", "", ""],
    ["Total", "$42.0", "", "10.1%"],
], widths=[2.1, 1.1, 1.3, R - 4.5], row_h=0.28, bold_rows=(5,), size=10.5)
y = pb.exhibit(s, M, 4.37, CW, 1.95, "Key Programs")
pb.photos(s, M, y, CW, [
    (IMG("b21_hangar.jpg"), "B-21 Raider stealth bomber"),
    (IMG("hawkeye.jpg"), "E-2 Hawkeye radar aircraft"),
    (IMG("sentinel.png"), "Sentinel ICBM (rendering)"),
    (IMG("cygnus.jpg"), "Cygnus cargo craft at the space station"),
], h=1.12)
pb.source(s, "Source: Northrop Grumman 2025 annual report (Form 10-K); Q2 2026 earnings release. "
             "Photos: U.S. Air Force, U.S. Navy, NASA (public domain).\n"
             "Note: Segments also sell to each other; those sales are removed from the total.")
pb.notes("FILL IN the three lines. Keep it to what a non-finance friend would follow.\n\n"
         "The segment table comes from the 10-K: Aeronautics $12,992M, Defense $8,002M, Mission "
         "$12,506M, Space $10,771M; total sales $42.0B. Customer mix and contract types are in the "
         "10-K business section and revenue footnote.")

# 4 ------------------------------------------------------------------ industry
s = pb.page("The Defense Industry", "How big it is, how fast it grows, and where Northrop ranks")
L = 6.35; R = CW - L - 0.25; xr = M + L + 0.25
y = pb.exhibit(s, M, BODY_Y, L, 2.3, "Size and Growth")
pb.table(s, M, y, L, ["", "Value", "Source"], [
    ["Market size (name the market)", TBD, TBD],
    ["Past growth, per year", TBD, TBD],
    ["Expected growth, per year", TBD, TBD],
    ["Northrop\u2019s rank vs. peers", TBD, TBD],
], widths=[2.9, 1.3, L - 4.2], align=["l", "l", "l"], row_h=0.33, size=10.5)
y = pb.exhibit(s, xr, BODY_Y, R, 2.3, "How the Industry Works")
pb.bullets(s, xr, y, R, [
    ("Customers:", "[Who buys and how budgets get set.]"),
    ("Competition:", "[How contracts are won.]"),
    ("Barriers to entry:", "[Why new competitors struggle.]"),
], size=11.5, gap=8)
y = pb.exhibit(s, M, 3.92, CW, 2.45, "How Northrop Compares", units="($ in billions)")
pb.table(s, M, y, CW,
         ["Company", "Ticker", "2025 Revenue", "Main Business", "Competes With Northrop In"], [
    ["Lockheed Martin", "LMT", TBD, TBD, TBD],
    ["RTX", "RTX", TBD, TBD, TBD],
    ["General Dynamics", "GD", TBD, TBD, TBD],
    ["L3Harris Technologies", "LHX", TBD, TBD, TBD],
    ["Northrop Grumman", "NOC", "$42.0", TBD, "\u2013"],
], widths=[2.6, 0.9, 1.5, 3.1, CW - 8.1], align=["l", "l", "r", "l", "l"],
         row_h=0.29, highlight=(4,), size=10.5)
pb.source(s, "Source: Northrop Grumman 2025 annual report (Form 10-K). Market and peer data: " + TBD + ".")
pb.notes("FILL IN size and growth from a named source (U.S. defense budget request, SIPRI, or an "
         "industry report) and cite it. Peer revenue comes from each company's 2025 10-K.")

# 5 ------------------------------------------------------------------ early view
s = pb.page("Our Early View", "We lean [Buy / Hold / Sell] because [one sentence].")
half = (CW - 0.25) / 2
for k, head in enumerate(["Why It Could Work (Bull Case)", "What Could Go Wrong (Bear Case)"]):
    x = M + k * (half + 0.25)
    y = pb.exhibit(s, x, BODY_Y, half, 3.05, head)
    pb.table(s, x, y, half, ["#", "Point", "Evidence So Far", "Still Need"],
             [[str(i), "[Point]", TBD, TBD] for i in (1, 2, 3)],
             widths=[0.35, 2.3, 1.5, half - 4.15], align=["l", "l", "l", "l"], row_h=0.55, size=10.5)
FW = 2.9
QW = CW - FW - 0.25
y = pb.exhibit(s, M, 4.67, QW, 1.65, "Questions We Still Need to Answer")
pb.figure(s, M + QW + 0.25, 4.67, FW, 1.5, IMG("b21_refuel.jpg"),
          "B-21 Raider refueling from a KC-135, April 2026",
          "Photo: U.S. Air Force (public domain)")
pb.bullets(s, M, y, QW, [
    "1. [Question]",
    "2. [Question]",
    "3. [Question]"], size=11.5, gap=4)
pb.notes("FILL IN the lean, three bull and three bear points, and what evidence each still needs.\n\n"
         "Starting points from the Q2 2026 release (use or discard). Bull: record $104.7B backlog; "
         "management says demand is coming from missiles, missile defense, autonomous aircraft and "
         "space; Northrop builds the B-21 and Sentinel. Bear: Q2 margin fell to 10.1% after $159M of "
         "charges on two programs; early B-21 production is fixed-price, so cost overruns hit Northrop.")

# 6 ------------------------------------------------------------------ where we differ
s = pb.page("Where We Differ From the Market", "What investors expect today, and why we see it differently")
y = pb.exhibit(s, M, BODY_Y, CW, 2.35, "The Disagreement")
pb.table(s, M, y, CW,
         ["Topic", "What the Market Thinks", "What We Think", "How We\u2019ll Know"],
         [["[Topic]", TBD, TBD, TBD]] * 3,
         widths=[2.3, 3.0, 3.0, CW - 8.3], align=["l"] * 4, row_h=0.42, size=10.5)
half = (CW - 0.25) / 2
y = pb.exhibit(s, M, 3.97, half, 2.35, "What the Market Is Saying")
pb.bullets(s, M, y, half, [
    ("Analysts:", "[Buy/hold/sell count and average price target.]"),
    ("Stock price:", "[How it has done this year vs. the S&P 500.]"),
    ("Valuation:", "[Price-to-earnings vs. its own history and peers.]"),
], size=11.5, gap=8)
xr = M + half + 0.25
y = pb.exhibit(s, xr, 3.97, half, 2.35, "What Northrop Just Reported (Q2 2026)")
pb.bullets(s, xr, y, half, [
    ("Results:", "Sales of $10.9B, up 5% from a year ago; operating margin of 10.1%."),
    ("Outlook raised:", "2026 sales of $43.75B to $44.25B; adjusted EPS of $28.60 to $29.10."),
    ("Record backlog:", "$104.7B after $20.0B of new orders in the quarter."),
    ("Charges:", "$159M on two programs: a new missile (SiAW, $68M) and a rocket booster (GEM 63XL, $91M)."),
], size=10.5, gap=5)
pb.source(s, "Source: Northrop Grumman Q2 2026 earnings release (July 21, 2026). Market data: " + TBD + ".")
pb.notes("FILL IN the three topics. This is the page the audience will push on: what does the market "
         "believe, what do we believe, and what would prove us right? One candidate: a record "
         "backlog next to a stock that fell on Q2 margins. Confirm the price move with a dated source.")

# 7 ------------------------------------------------------------------ team
s = pb.page("Our Team", "Who owns each part of the research")
y = pb.exhibit(s, M, BODY_Y, CW, 4.6, "Research Sections")
pb.table(s, M, y, CW, ["Section", "Owner", "What It Covers"], [
    ["1. Company and Industry", "[Name]", "What Northrop does, its segments, and its competitors"],
    ["2. Investment Thesis", "[Name]", "The bull and bear case, and where we differ from the market"],
    ["3. Financials", "[Name]", "Past results, margins, and cash flow"],
    ["4. Valuation", "[Name]", "What the stock is worth: DCF, multiples, price target"],
    ["5. Catalysts and Risks", "[Name]", "What could move the stock, and what could break our view"],
], widths=[3.0, 2.2, CW - 5.2], align=["l"] * 3, row_h=0.6, size=12)
pb.notes("FILL IN one owner per section. Each owner presents their own page at the final pitch.")

print(pb.save(OUT))
