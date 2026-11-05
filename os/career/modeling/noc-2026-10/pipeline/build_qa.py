"""NOC Q&A prep that follows the 10-slide deck in order (Kenneth, 2026-11-05: 'it should cover the whole deck').
Sections run slide by slide, then model integrity, curveballs and the 11-year backup. A slide map at the top points each slide to its questions.
Numbers come from qa_engine (asserted equal to the workbook's Pitch DCF tab) and facts.json."""
import sys, json
import pymupdf
from qa_engine import *  # noqa: F401,F403  (fx, pv, V, N, x, P, m, m0, bn, pc, p, OUT, ...)

RW = pv["rows"]
mmf = lambda v: f"${v:,.0f}mm"
N.update(rev25=mmf(RW["D6"]), rev30=mmf(RW["I6"]), gmin=p(min(RW[c + "7"] for c in "EFGHI")), gmax=p(max(RW[c + "7"] for c in "EFGHI")),
         ebitda25=mmf(RW["D8"]), ebitda30=mmf(RW["I8"]), fcf26=mmf(RW["E16"]), fcf30=mmf(RW["I16"]), cnt26=mmf(RW["E17"]), pv26=mmf(RW["E20"]),
         stubp=p(RW["E17"] / RW["E16"], 0), nov3=m(px0), nov3up=pc(WV / px0 - 1), dps=m(fx["dps"]), ebitda26=mmf(RW["E8"]),
         df26=f"{RW['E19']:.3f}", df30=f"{RW['I19']:.3f}", eqmv=bn(px0 * sh))
QA, SEC = [], []


def sec(t):
    QA.append(("H", t))


def q(a, b):
    QA.append(("Q", a, b))


sec("Slides 1-2: Cover and Executive Summary")
q("Give me the pitch in 30 seconds.",
  f"Buy NOC. Our 5-year DCF gives {N['WV']} a share, {N['WVup']} above today's {N['P']}, and the 12-month target is {N['PT']}. The stock is {N['hi52']} below its "
  f"52-week high while estimates went up in October. B-21 and Sentinel keep growth above GDP past 2030, and our terminal value of {N['m30']} FY30 EBITDA is below the "
  f"{N['evx']} NOC trades at today.")
q("How did you get the price target?",
  f"A 5-year DCF. FY26-30 free cash flow comes from guidance and the JPM and UBS models. We discount it at a {N['wacc75']} WACC ({N['pv5']} of present value) and add a "
  f"terminal value of {N['tvbn']} at the end of 2030, which is {N['m30']} FY30 EBITDA or {N['g0']} growth forever. That's an enterprise value of {N['evbn']}, "
  f"{N['eqbn']} of equity and {N['WV']} a share. Rolled forward a year at the {N['ke75']} cost of equity, less about $10 of dividends, the target is {N['PT']}.")
q("Why is the rating based on intrinsic value and not the 12-month target?",
  f"Because a stock at exactly fair value still earns its cost of equity, about 8%, over a year; rating on the target would flatter the call. The rule is BUY if "
  f"intrinsic value is at least 10% above the price. We're at {N['WVup']}.")
q("What's the upside versus the downside?",
  f"Upside to the target is {N['PTup']}. On the downside, at a beta of 1.00 the value is {N['W1']} ({N['W1up']}), and the worst corner of our sensitivity table "
  f"({N['wmax']} WACC, {N['gdnr']} growth) is {N['corner']} ({N['corneru']}). Our longer-range bear scenario, a budget slowdown after FY27, is worth {N['bear']} ({N['bearup']}).")
q("Why now?",
  f"The price fell {N['hi52']} from the high while fundamentals improved: a Q3 beat, 2026 EBIT and EPS guidance raised, a record $109.6bn backlog and a 1.5x book-to-bill. "
  "In the next 12 months the catalysts are FY27 appropriations after the midterms, Sentinel Milestone B and the 2028 outlook in January.")
q("Give me the thesis in one sentence.",
  f"Northrop is cheaper, not weaker: B-21 and Sentinel keep growth going past 2030, the price assumes they don't, and our DCF says it's worth {N['WV']} with no multiple expansion.")
q("What do you mean by a 2030 growth cliff?",
  "Consensus models growth fading toward GDP once today's programs mature around 2030. We think B-21 capacity, Sentinel production and allied demand keep growth above that "
  "into the mid-2030s, so the slowdown the price implies is unlikely.")
q("How is the expected 12-month return calculated?",
  f"The {N['PT']} target plus about {N['dps']} of dividends over the next 12 months, against today's {N['P']}: that's {N['TSR']}.")
q("What is backlog, and what is book-to-bill?",
  f"Backlog is signed orders not yet delivered: $109.6bn at Sept 30, a record, about {N['bl']} FY26E revenue. Book-to-bill is new orders divided by sales; Q3's 1.5x means "
  "Northrop booked $1.50 of new work for every $1 it delivered, so backlog grew.")
q("How do you get the market cap and the 13.8x EV/EBITDA?",
  f"Market cap is {N['P']} x 142.4mm diluted shares = {N['mcap']}. Add about $11.5bn of net debt for an enterprise value of {N['mev']}, and divide by FY26E EBITDA of "
  f"{N['ebitda26']}: {N['evx']}.")
q("What are the four programs on the summary slide?",
  "B-21 Raider: the Air Force's new stealth bomber, where Northrop is the sole prime and production capacity is up 25%. Sentinel: the new ICBM that replaces Minuteman III, "
  "with Milestone B targeted by the end of 2026. E-2D Hawkeye: the Navy's carrier-based early-warning aircraft. Cygnus: the cargo spacecraft that resupplies the space station, "
  "part of Space Systems (24% of segment sales).")
q("Why does NATO spending matter for a U.S. company?",
  "It's the growth leg outside the U.S. budget. NATO allies committed to spend 5% of GDP on defense by 2035, and Northrop's goal is to double annual international sales to $10B by 2031.")
q("Why don't you show broker price targets?",
  "Because they're opinions about multiples, not a valuation, and we didn't want the call to lean on them. If asked: six post-Q3 targets run from $430 to $698, "
  f"median {N['med']}, close to our {N['PT']} target, but we got there from cash flows.")

sec("Slide 3: Our Thesis (where we differ from the Street)")
q("What is the market missing?",
  "How long the growth lasts. Consensus out-year numbers fade after 2030, while B-21 capacity, Sentinel production and NATO spending all run into the mid-2030s.")
q("Why do you think margins go up from here?",
  "Q3 segment margin was 12.1% and 2026 EPS guidance has been raised twice. The big charges ($477M on B-21 in 2025, $159M on SiAW and GEM 63XL in Q2 2026) were on early, "
  "fixed-price work. UBS expects B-21 dilution in Aeronautics to peak in 2027 and then ease, and our FY30 margin of 11.5% is UBS's own number.")
q("Northrop lost F/A-XX to Boeing. Isn't that a big deal?",
  "It's a lost option, not lost revenue. 2026 guidance never included F/A-XX, and at Q3 guidance held while the EPS guide went up. Losing it frees engineers and capex for "
  "B-21 and Sentinel, where Northrop is the sole prime. The stock fell about 4% to near its 52-week low on the news, which we think priced in more than the economics.")
q("What is the ~$2.1B of 2027 capex for?",
  f"Mostly faster B-21 production, including the new Palmdale line. Our model has capex at 4.5% of revenue in FY27, about {mmf(-RW.get('F13', 0)) if RW.get('F13') else '$2.1B'}, "
  "so the step-up is already in our cash flows. It's the main reason FY27 free cash flow is flat with FY26.")
q("What is the Palmdale line?",
  "A new B-21 final assembly line at Northrop's Palmdale, California site. It broke ground on Oct 13, 2026 (The Aviationist) and is the physical proof of the 25% capacity increase.")
q("Isn't a stock down 32% a value trap?",
  "A value trap gets cheaper while the business gets worse. Here guidance, estimates and backlog all rose while the price fell: a valuation reset, not a deteriorating business.")
q("What would change your mind?",
  "A 2028 guide no faster than 5-7% growth, or a new B-21 or Sentinel charge above $500M. Both are sell signals on the risks slide, set before we presented.")

sec("Slide 4: Catalysts (next 12 months)")
q("When does the FY27 budget get passed, and what are you watching?",
  "Appropriations and the $350bn reconciliation request were pushed past the Nov 3 midterms, so we expect action from December 2026 to early 2027. "
  "We watch the enacted total against the $1.5T request and whether B-21 and Sentinel are fully funded.")
q("What is Sentinel Milestone B, and why does it matter?",
  "Milestone B is the Pentagon's formal approval to enter engineering and manufacturing development. Sentinel lost its Milestone B after a cost breach; the Air Force targets "
  "a new one by the end of 2026 with a rebaselined contract, and a first flight in 2027 (GAO projects March 2028). An on-schedule decision with no new cost growth removes a big overhang.")
q("Why is Q4 earnings a catalyst?",
  "In late January 2027 Northrop updates its 2027 guide and may first frame 2028. Our thesis needs 2027 held at 5-7% sales growth and signs that 2028 is faster.")
q("What if none of these happens on time?",
  "The value doesn't depend on any one date; the catalysts are what close the gap between the price and the value, so a delay pushes the timing out. "
  "A miss on the same items, such as a budget cut or a new charge, is a sell signal on the next slide.")
q("What about a continuing resolution?",
  "A CR freezes new starts and funding increases, which delays the ramp rather than cancelling it. B-21 and Sentinel are nuclear-triad priorities that have historically been protected. "
  "If a CR runs through most of 2027, we exit (kill condition).")
q("How exposed is Northrop to Golden Dome?",
  "We model no explicit Golden Dome revenue. About $17.5bn of FY27 Golden Dome funding is requested mostly through reconciliation, the part of the budget most at risk. "
  "It's upside if it comes, not something our value depends on.")

sec("Slide 5: Risks and Sell Signals")
q("What would make you sell?",
  "Any one of: FY27 appropriations below FY26 or a CR through most of 2027; a new B-21 or Sentinel charge over $500mm; a 2028 growth guide no faster than 5-7%; "
  f"or the price breaking below our bear value of about {N['bear']}.")
q("What's the single biggest risk?",
  "Washington. FY27 appropriations and reconciliation money were pushed past the midterms, and Northrop's revenue is almost all U.S. government. Second is execution on fixed-price programs.")
q("What if the defense budget slows after the midterms?",
  "Slower growth cuts FY28-30 cash flow and the terminal value. Our bear scenario (FY28-30 growth of 5%, 4% and 3.5%, flat margins) is worth "
  f"{N['bear']} ({N['bearup']}). That's our main risk and our first kill condition.")
q("Why a $500M charge threshold?",
  "It's about 10% of a year's segment operating income (2026 guide $4.94-5.04bn): big enough to signal a program problem rather than normal noise.")
q("How do you treat B-21 losses?",
  "Through the margin path, which includes B-21's low early-production margins. The real risk is another charge (the 2023 one was $1.56bn); a new charge over $500mm is a kill condition.")
q("Barclays says Northrop is underexposed to missiles. Response?",
  "Fair point: weapons are about 8% of sales. But they're growing faster than the company, solid rocket motor capacity has doubled, and Northrop is going after second-source positions "
  "on GMLRS, PrSM and PAC-3 (UBS). The thesis rests on B-21 and Sentinel, not missiles.")
q("What about new entrants like Anduril?",
  "They compete for new, smaller, attritable programs. Northrop's value sits in sole-source franchises (B-21, Sentinel, strategic space) with decades-long production and sustainment tails.")
q("Some funds can't own defense stocks. Does that matter?",
  "ESG exclusions narrow the buyer base, which can keep the multiple lower. That's part of why we don't assume multiple expansion.")
q("What are you most likely wrong about?",
  f"The discount rate and the terminal growth rate. If beta is closer to 1.00, or growth after 2030 is 2.5% instead of {N['g0']}, this is a Hold. That's why the appendix shows the grid.")

sec("Slide 6: What Has Changed Since Our First Review")
q("What changed since your October 1 first review?",
  f"The stock is up 9% ($482.00 to {N['P']}), including 4.6% on Q3 day. Q3 beat on margins (segment 12.1%), backlog hit a record, and 2026 EPS guidance was raised for "
  "the second time this year. Northrop gave a first 2027 outlook of 5% to 7% sales growth with 2028 faster. The 10-year fell from 5.24% to 4.95%, and the FY27 budget was "
  f"pushed past the midterms. Be upfront that about {N['octd']} of our value comes from lower rates: at October 1 rates it would be {N['oct']}, a Hold.")
q("Walk me through Q3 against Q2.",
  "Q3 sales were $11.1B, up 7% from $10.4B a year earlier, after Q2's $10.9B (+5%). Diluted EPS was $7.89 against a $7.16 Bloomberg consensus. Net awards of $16.4B "
  "(book-to-bill 1.5x) lifted backlog to a record $109.6B, from $104.7B at June 30 and $95.7B at the end of 2025. Q2 had $159M of program charges.")
q("How did 2026 guidance change through the year?",
  "Sales held at $43.75B to $44.25B and free cash flow at $3.1B to $3.5B. MTM-adjusted EPS went from $27.40-27.90 in January to $28.60-29.10 in July and $29.35-29.75 in October. "
  "Segment operating income went from $4.85-5.00B to $4.94-5.04B.")
q("How far did the stock and rates move since October 1?",
  f"The stock went from $482.00 ($68.5B market value) to {N['P']} ({N['mcap']}), up 9.0%, with closes between $473 and $565. The 10-year fell from 5.24% to 4.95% "
  "and the BBB yield from 6.19% to 6.05%.")
q("Why did the stock rise 9% since October 1?",
  "Mostly Q3. It rose 4.6% on Oct 20 on the margin beat, the raised EPS guidance and the first 2027 outlook, and closed as high as $565 in late October.")
q("Why did the stock fall 4.5% on November 4?",
  f"It closed at {N['P']} on Nov 4, down from {N['nov3']}, the day after the midterm elections. Guidance, backlog and our cash flows didn't change that day. It matters for the "
  f"rating: at the Nov 3 close our value was only {N['nov3up']} above the price, a Hold. The Buy needs the price under {N['thr']}. Check the news for the reason before you present.")
q("What's the difference between segment margin (12.1%) and operating margin (11.4%)?",
  "Segment margin is the four segments' profit before corporate items. Operating margin is after unallocated corporate costs and the FAS/CAS pension adjustment. "
  "Operating margin rose from 10.1% in Q2 to 11.4% in Q3.")
q("What is MTM-adjusted EPS?",
  "EPS excluding mark-to-market pension gains and losses, which swing with markets and interest rates rather than with the business. It's the EPS Northrop guides to: "
  "$29.35-29.75 for 2026, raised from $28.60-29.10 in July.")
q("What does 'first guide brackets consensus' mean?",
  "Northrop's first 2027 sales outlook of 5% to 7% has the Street's roughly 6% in the middle, so it confirmed growth expectations instead of cutting them. "
  "It also guided 2027 FCF to $3.3-3.7bn and segment margin up 10-20bp.")
q("What is the strategic review of microelectronics and quantum?",
  "Northrop is reviewing those businesses, including a possible separation. We don't model it; a sale or spin would be a portfolio-focus positive, not part of our value.")
q("How big is the international opportunity?",
  "Northrop's goal is to double annual international sales to $10B by 2031, helped by NATO's 5%-of-GDP commitment. We don't model the target explicitly; it sits inside the broker growth rates we use.")

sec("Slide 7: Why Northrop Grumman and What It Does")
q("Why did you pick Northrop?",
  "The B-21, Sentinel and a record backlog tie it to a growing defense budget, and the cost worries that sent it 32% below its high made it a real test: is it cheaper "
  "because it's weaker, or just cheaper? Our answer is just cheaper.")
q("What does Northrop do, and how does it make money?",
  "Aerospace and defense systems in four segments: Aeronautics (29% of segment sales), Mission Systems (28%), Space (24%) and Defense Systems (18%). It wins large "
  "multi-year government contracts and books revenue as it develops, builds and delivers under them.")
q("Who is the customer, and is 84% from the U.S. government a risk?",
  "The U.S. government, mainly the DoD and NASA, was 84% of 2025 sales, down from 87% in 2024. That's concentration, but in the most creditworthy customer there is, on "
  "multi-decade programs. The real risk is budget timing, which is why it's our first risk.")
q("Which segment matters most?",
  "Aeronautics is the largest (29%, home of B-21) but had the lowest Q3 margin (10.5%) because of early B-21 production. Mission Systems is the most profitable (15.8% in Q3); "
  "Space (11.3%) and Defense (10.8%) round it out. Most of the margin upside is Aeronautics as B-21 matures.")
q("How much of revenue is covered by backlog?",
  f"Backlog is $109.6bn, about {N['bl']} FY26E revenue, and Q3 book-to-bill was 1.5x. All four segments have a trailing book-to-bill above 1.1x (Deutsche Bank).")

sec("Slide 8: The Defense Industry")
q("How big is the industry, and how fast does it grow?",
  "The SIPRI Top 100 arms producers had $679bn of revenue in 2024. It grew 2.6% a year from 2015 to 2024 (26% in total) and 5.9% in 2024 alone. Northrop ranks third globally.")
q("Who does Northrop compete with?",
  "Lockheed ($75.0bn of 2025 revenue) in space and missile defense, RTX ($88.6bn, including commercial aerospace) in radar and sensors, General Dynamics ($52.6bn) in munitions "
  "and C4ISR, and L3Harris ($21.9bn) in space sensors. Northrop is $42.0bn.")
q("What keeps new competitors out?",
  "Security clearances, export controls, heavy capital needs and decades of incumbency. A few primes bid on large multi-year programs; new entrants win smaller, attritable work first.")
q("Is the $1.5T FY27 budget real?",
  "It's a request, not enacted spending, and it includes the $350bn reconciliation piece that was pushed past the midterms. We don't need all of it: our forecast uses company "
  "guidance and broker models, not the request.")

sec("Slide 9: Valuation (the discount rate)")
q("What WACC do you use and how is it built?",
  f"{N['wacc75']}. Cost of equity is {N['ke75']}: 4.95% risk-free plus beta 0.75 times a 4.41% equity risk premium. Pre-tax cost of debt is 6.05% (the BBB yield), "
  "taxed at 21%. Weights are market values, about 84% equity and 16% debt ($15.2bn).")
q("Why a beta of 0.75?",
  "It's Northrop's published beta (Infront Analytics, 0.62 against the Dow) after the standard Blume adjustment (0.67 x raw + 0.33), the same adjustment Bloomberg uses. "
  "It sits between the defense-prime peer average of 0.45 (Blume-adjusted, our own 5-year regressions) and Damodaran's industry beta of 1.00.")
q("Damodaran's industry beta is 1.00. Why not use it?",
  "That industry is 79 companies, many of them commercial aerospace names whose revenue follows airline cycles. Northrop's revenue is mostly the U.S. budget, which doesn't move with GDP. "
  f"We show 1.00 anyway: the WACC is {N['wacc1']} and the value {N['W1']} ({N['W1up']}), a Hold. We're not hiding that.")
q("Your regression beta for Northrop is negative. Doesn't that mean almost no market risk?",
  "No, and that's why we don't use it. The 5-year monthly beta is -0.13 with an R-squared of 1%; the peers are no better (LMT +0.07, GD +0.30, LHX +0.47, HII +0.17, "
  "all R-squared 8% or less). Defense stocks move on budgets and program news, not the market, so those regressions can't set a discount rate.")
q("Isn't 0.75 just a number picked to get a Buy?",
  "Here's the market's own evidence: JPM and Wells Fargo value Northrop at 22x FCF, a 4.5% FCF yield. At 2.5% growth that implies a cost of equity of about 7%, a beta near 0.5. "
  f"So 0.75 is more conservative than how the Street already prices the stock. Today's {N['P']} implies a beta of {N['bimp']} (WACC {N['wimp']}) in our DCF.")
q("What happens to the call if beta is 0.85?",
  f"The value is {N['W85']} ({N['W85up']}) at a {N['wacc85']} WACC: a Hold. The Buy needs a beta of about {N['bbuy']} or less, and we say so up front.")
q("How sensitive is the value to WACC?",
  f"Very. Cut it 50bp and the value is {N['dn50']} ({N['dn50u']}); add 50bp and it's {N['up50']} ({N['up50u']}), a Hold. The Buy clears the 10% bar by only about "
  f"{N['spare']} a share, which is roughly {N['cush']}bp of WACC. The discount rate is the assumption to defend.")
q("If rates rise 50bp, what happens?",
  f"Roughly the WACC +50bp case: {N['up50']} ({N['up50u']}). The Buy goes away and it's a Hold. A long-duration story is rate-sensitive, and we say that plainly.")
q("Where does the 4.41% equity risk premium come from?",
  "Damodaran's implied ERP for the S&P 500 on 1 November 2026, the month of our valuation date: the version based on trailing-12-month cash returns adjusted to a sustainable "
  f"payout (his ERPbymonth.xlsx). His plain trailing-12-month figure is 3.79%; using it would lift our value to {N['erp379']}. We use the higher premium on purpose.")
q("Why the 10-year Treasury at 4.95% and the BBB yield at 6.05%?",
  "Both are FRED closes on 3 Nov 2026 (DGS10 and the ICE BofA BBB effective yield), the same date as the model's share price. Northrop's debt is BBB-rated, so the BBB index is a fair "
  "marginal cost of new debt. It's above Northrop's embedded cost, which is the conservative direction.")
q("Why 21% tax in WACC but 13-18% on EBIT?",
  "The debt tax shield is worth the statutory marginal rate, 21%. Tax on operating profit is the effective rate Northrop pays: 13.4% in FY26 (the Q3 rate) rising to 17.5% by FY30 "
  "(JPM for FY26-28), because of R&D credits and FDII.")

sec("Slide 9: Valuation (terminal value, multiples and the rating)")
q("Walk me through the DCF table on the valuation slide.",
  f"PV of FY2026-30 free cash flow is {mmf(V[25])}. The terminal value of {mmf(V[26])} is worth {mmf(V[30])} today. Together that's an enterprise value of {mmf(V[31])}. "
  f"Less {mmf(-(V[33] + V[34]))} of net debt gives {mmf(V[35])} of equity; divided by 142.4mm shares, {N['WV']} a share, {N['WVup']} above {N['P']}.")
q("When does the rating change?",
  f"It turns Hold above about $537 a share ({N['thr']}, our value divided by 1.10). At beta 1.00 the value is about $478 ({N['W1']}), also a Hold.")
q("How do you get the terminal value?",
  f"It's the value at the end of 2030 of everything after 2030: {N['tvbn']}. Said two ways, that's {N['m30']} FY30 EBITDA or {N['g0']} growth forever after FY30. "
  "It comes from our longer-range forecast (FY31-36 under bear, base and buy scenarios, then 2.5% growth); the slide shows it as a 5-year DCF because that's easier to read.")
q(f"Why {N['g0']} growth and not 2.5%?",
  "Because growth doesn't drop to 2.5% the day after 2030. B-21 capacity is up 25% and Sentinel production runs into the mid-2030s, so our longer forecast fades growth to 2.5% "
  f"by FY35-36. Collapsing that into one rate after FY30 gives about {N['g0']}. At exactly 2.5% the value is {N['g25']} ({N['g25u']}), a Hold, so this matters.")
q(f"Isn't {N['m30']} FY30 EBITDA aggressive?",
  f"It's below where Northrop trades today ({N['evx']} FY26E EBITDA) and below the 13.5x-15.5x range it has traded in (Cestrian, UBS, JPM). At the template's 14.5x exit and our WACC "
  f"the value would be {N['ex145']} ({N['ex145u']}). We're assuming the multiple comes down, not up.")
q("How much of the value is terminal value?",
  f"{N['tvp']} of enterprise value, which is normal for a 5-year DCF. That's why we show the growth sensitivity: at {N['gdnr']} the value is {N['gdn']} ({N['gdnu']}); at {N['gupr']} "
  f"it's {N['gup']} ({N['gupu']}). The Buy holds while terminal growth stays at {N['gbe']} or more.")
q("What does the original 5-year template say?",
  f"As built it uses beta 1.00 (an 8.6% WACC) and gives two answers: {N['perp']} ({N['perpup']}) with 2.5% growth and {N['exit']} ({N['exitup']}) with a 14.5x exit. They "
  f"disagree because 14.5x implies {N['implg']} growth forever and 2.5% implies only a {N['implx']} exit. We use the beta-0.75 WACC and one terminal value between the two.")
q("Why not just use a 14.5x exit and show more upside?",
  f"Because it assumes the market pays 14.5x EBITDA for Northrop forever. Our terminal value is {N['m30']}, below today's multiple, and still gives a Buy, which is the stronger argument.")
q("How does Northrop look on multiples, and how are they calculated?",
  f"About {N['evx']} FY26E EV/EBITDA, {N['pe']} P/E and a {N['fcfy']} FCF yield, against a 52-week range of $470 to $774. The P/E is {N['P']} over the $29.55 midpoint of "
  f"2026 EPS guidance; the FCF yield is the $3.3bn midpoint of 2026 FCF guidance over the {N['mcap']} market cap.")
q("Why a 10% band for the rating?",
  "It's our fund's rule: BUY at 10% or more above the price, SELL at 10% or more below, Hold in between. It stops us calling a Buy on a few percent of model noise, "
  "and it's why we say up front that this Buy is narrow.")
q("Why mid-year discounting?",
  "Cash comes in through the year, not on Dec 31, so each year's cash flow is discounted from the middle of the year. The terminal value is discounted from the end of FY30. "
  "Year-end discounting would lower the value slightly.")
q("What is the current price implying?",
  f"In our DCF, {N['P']} implies a beta of {N['bimp']} (WACC {N['wimp']}), or terminal growth of {N['gimp']} at our WACC. At beta 1.00 it implies {N['gimp1']} growth. "
  "The market prices Northrop as a market-risk stock with ordinary long-term growth; we think both are wrong for a company with 2.5x backlog-to-revenue.")
q("JPM rates it Neutral and calls the valuation elevated. Response?",
  f"JPM's own target is $605, 15% above today's {N['P']}; the 'elevated' comment refers to where the stock traded before the 32% drawdown. Bloomberg shows 16 Buys, 9 Holds and 1 Sell.")
q("Barclays has a $430 target. Why are they wrong?",
  "They might not be; that's close to our bear scenario. Barclays uses 15.7x FY27E P/E ex-pension with lower growth and margins. Where we differ is duration: Barclays doesn't credit the 2030s production tail.")

sec("Slide 10: Appendix (cash flows, inputs and the sensitivity table)")
q("Walk me through the cash flow table.",
  f"Revenue grows from {N['rev25']} in FY25 to {N['rev30']} in FY30 ({N['gmin']} to {N['gmax']} a year), and EBITDA from {N['ebitda25']} to {N['ebitda30']}. Unlevered free cash "
  f"flow goes from {N['fcf26']} in FY26 to {N['fcf30']} in FY30. Each year is discounted at {N['wacc75']} from the middle of the year; the present values add up to {N['pv5']}.")
q("Why is FY26's present value so small?",
  f"Our valuation date is Nov 3, so only the last {N['stubp']} of FY26 is still ahead of us: {N['cnt26']} of {N['fcf26']}, worth {N['pv26']} today. The cash generated earlier "
  "in the year is already in the Sept 30 balance sheet we use for net debt.")
q("How do I read the sensitivity table?",
  f"Rows are the WACC, columns are perpetual growth after 2030, and the bold middle cell is our {N['WV']}. One step either way shows the two assumptions to defend: 50bp higher WACC "
  f"is {N['up50']} and 50bp lower growth is {N['gdn']}, both Holds.")
yr = lambda r, f: " / ".join(f(RW[c + str(r)]) for c in "EFGHI")
G_ = pv["grid"]
q("Give me the table year by year.",
  f"FY26 to FY30: revenue {yr(6, lambda v: f'{v:,.0f}')} ($mm); revenue growth {yr(7, lambda v: f'{v:.1%}')}; EBITDA {yr(8, lambda v: f'{v:,.0f}')}; "
  f"EBIT margin {yr(10, lambda v: f'{v:.1%}')}; unlevered free cash flow {yr(16, lambda v: f'{v:,.0f}')}; discount factor {yr(19, lambda v: f'{v:.3f}')}; "
  f"present value {yr(20, lambda v: f'{v:,.0f}')}.")
q("What does the whole sensitivity table say?",
  " ".join(f"At a {G_['wacc'][i]:.2%} WACC: " + ", ".join(f"${G_['v'][i][j]:,.0f} at {G_['g'][j]:.2%} growth" for j in range(3)) + "." for i in range(3))
  + " Only the cells at or above $578 (10% over the price) are a Buy.")
q("What are the discount factors?",
  f"1 / (1 + {N['wacc75']}) raised to the years from Nov 3 to the middle of each fiscal year: {N['df26']} for FY26 down to {N['df30']} for FY30.")
q("How do you get the 84/16 weights and the 4.78% after-tax cost of debt?",
  f"Equity at market value is the Nov 3 price of {N['nov3']} x 142.4mm shares = {N['eqmv']}; debt is $15.2bn; so about 84% equity and 16% debt. "
  "The after-tax cost of debt is the 6.05% BBB yield x (1 - 21%) = 4.78%.")
q("Why the 10-year Treasury and not the 30-year?",
  "The 10-year is the standard risk-free rate for a company valuation and is closest to the duration of our cash flows. A 30-year yield is usually higher, which would lower the value.")
q("Where do the FY26-30 revenue numbers come from?",
  "FY26 is the guidance midpoint ($43.75-44.25bn). FY27 is the 6% midpoint of the 5-7% guide. FY28 is the average of JPM (6.6%) and UBS (7.5%), because Northrop says 2028 accelerates. "
  "FY29-30 come from UBS (8.2%, 7.1%), the only broker that forecasts that far.")
q("Is an 11.5% EBIT margin by FY30 realistic?",
  "It's UBS's FY30 number, up from 10.8% in FY25, about 15-20bp a year. Q3 segment margin was already 12.1%. B-21 dilution in Aeronautics peaks in 2027 and then eases (UBS).")
q("Capex looks high. Why?",
  "4.5% of revenue in FY27-28 reflects the roughly $400mm 2027 step-up (UBS, Deutsche Bank) and Northrop's $2.5bn B-21 investment over 2027-29. It eases to 4.0% by FY30, still above D&A of 3.7%.")
q("Working capital at 5% of revenue growth looks light against history.",
  "It's conservative against history. Non-cash working capital went from +$115mm in 2019 to -$2.46bn in 2025 while revenue grew $8.1bn: growth released cash, because customer "
  "advances rose from $2.24bn to $4.09bn. We assume a small 5% investment instead. The 39% figure some people quote comes from just two cash-flow years. "
  f"Even at 39%, our full model (which fades growth after 2030) gives {N['wc39f']} ({N['wc39fu']}), a Hold. Don't quote the 5-year shortcut here: it carries FY30's "
  "7% growth working-capital drag into perpetuity and overstates the hit.")
q("Why treat stock-based compensation as a cash cost?",
  "SBC is real dilution. Expensing it in cash flow (0.28% of revenue) means we don't also dilute the share count for future grants. It's the more conservative treatment.")
q("Do your cash flows tie to guidance?",
  "They come in under it. Our FY27 unlevered FCF is about $3.5bn, the same as Northrop's guided $3.3-3.7bn even though guidance is after interest; add back about $0.5bn of after-tax "
  "interest and guidance implies roughly $4.0bn. Most of the gap is SBC treated as cash.")
q("What's in net debt?",
  "$15.2bn of debt (current $0.76bn plus noncurrent $14.4bn) less $3.7bn of cash, both from the Q3 2026 10-Q. Net debt is about $11.5bn, roughly 1.8x FY26E EBITDA.")
q("Why not include leases as debt?",
  "Operating lease cost already sits in EBIT, so the cash flows are after rent. Adding the $2.19bn lease liability as debt would count it twice unless we added rent back to EBITDA.")
q("How do you treat the pension?",
  "EBIT already excludes the non-operating FAS pension income (about $0.5bn a year), and the bridge leaves out the funded status. "
  f"The plans were net overfunded by about $2.06bn at FY25 ({N['pens']}/share after tax), so leaving it out is conservative.")
q("What share count do you use, and what about buybacks?",
  "142.4mm diluted (Q3 weighted average). Buybacks fell from $1.62bn in FY25 to $68mm in the first nine months of 2026 because cash is going into B-21 capacity. "
  "We don't model future buybacks, so a restart would add to per-share value.")

sec("Model integrity")
q("How do you know the model is right?",
  "Every check row is zero, an audit script shows no formula errors, and every headline number was recomputed separately in Python and matches to the cent. The Pitch DCF tab "
  "(the 5-year DCF on the slides) ties to the full model through five check rows, all zero. Every typed input has a source in column M.")
q("Did you find any errors in the original model?",
  "Yes. The exit-multiple terminal value multiplied FY30 EBITDA by the 2.5% growth rate instead of the 14.5x multiple, which showed $21.49 a share, and the same cell fed the "
  "sensitivity grid. It's fixed and logged in the Notes tab.")
q("Why are your inputs dated 3 November but the price is 4 November?",
  f"Rates and the BBB yield are FRED closes, which post a day late, so 3 November is the last full set. Upside is measured against the latest price, {N['P']}. "
  f"Re-weighting WACC at the 4 November price moves the value to {N['nowW']}.")
q("What isn't verified?",
  "Every input that moves the value is sourced: SEC XBRL, FRED, Damodaran, Yahoo and the broker notes. The only typed line not tied to XBRL is a historical working-capital change "
  "that feeds a ratio row, not the forecast.")

sec("Curveballs")
q("What does Northrop pay in dividends?",
  f"About {N['dps']} a share over the next 12 months, a {N['dy']} yield. It's included in the expected return, and the 12-month target is net of it.")
q("What's your one-line answer if someone says 'just tell me the number'?",
  f"{N['WV']} intrinsic value, {N['PT']} 12-month target, {N['WVup']} upside. It's a Buy at beta {N['bbuy']} or less and while the price is under {N['thr']}; at 0.85 or 1.00 it's a Hold.")

sec("Backup: the longer-range forecast behind the terminal value")
q(f"Where exactly does {N['m30']} come from?",
  f"From our 11-year model (FY26-36). Three scenarios at beta 0.75, bear {N['bear']}, base {N['base']} and buy {N['buy']}, weighted 25/50/25, give {N['WV']}. Keeping the FY26-30 "
  f"cash flows on the slide, the terminal value that gives the same {N['WV']} is {N['tvbn']}, which is {N['m30']} FY30 EBITDA. The DCF tab shows the bridge step by step; its check rows are zero.")
q("What are the three scenarios?",
  "Bear: the budget slows after FY27; FY28-30 growth of 5.0%, 4.0% and 3.5%, margins flat at 10.8%, tax rising to 21%. Base: guidance, JPM and UBS for FY26-30, growth fading "
  "to 2.5% by FY35, margin +15bp a year. Buy case: 6% growth held through FY32 on the B-21 and Sentinel ramps, then fading to 2.5% by FY36.")
q("Why weight them 25/50/25?",
  "It's a judgment: the base case is twice as likely as either tail. The bear case is a real budget slowdown (Barclays' view); the buy case needs the B-21 and Sentinel ramps to hold 6% growth through 2032.")
q("Why forecast past 2030 at all?",
  "Northrop's biggest programs don't peak by 2030. The February 2026 deal raises B-21 capacity by 25% and a new Palmdale line is being built; Sentinel reaches operational capability in "
  "the early 2030s. Forcing growth from 7% to 2.5% overnight in 2031 isn't how a business with $110bn of backlog behaves.")

# ---------- slide map, numbering, HTML -> PDF
n, smap, cur = 0, [], None
for item in QA:
    if item[0] == "H":
        cur = [item[1], None, None]; smap.append(cur)
    else:
        n += 1
        cur[1] = cur[1] or n
        cur[2] = n
CSS = """
body { font-family: sans-serif; font-size: 9.5pt; color: #1a1a1a; }
h1 { font-size: 20pt; color: #1F3864; margin: 0 0 2pt 0; }
h2 { font-size: 12.5pt; color: #FFFFFF; background-color: #1F3864; padding: 3pt 5pt; margin: 12pt 0 5pt 0; }
p.sub { color: #595959; font-size: 9pt; margin: 0 0 8pt 0; }
p.q { font-weight: bold; color: #1F3864; margin: 7pt 0 1pt 0; }
p.a { margin: 0 0 2pt 10pt; }
table { border-collapse: collapse; width: 100%; margin: 3pt 0 6pt 0; }
td, th { border: 1px solid #BFBFBF; padding: 2pt 4pt; font-size: 9pt; }
th { background-color: #F2F2F2; text-align: left; }
p.note { color: #595959; font-size: 8.5pt; }
"""
rows = [
    ("Rating", "<b>BUY</b> (intrinsic value at least 10% above price)"), ("Intrinsic value (5-yr DCF, beta 0.75)", f"{N['WV']} ({N['WVup']})"),
    ("12-month price target", f"{N['PT']} ({N['PTup']}); expected total return {N['TSR']}"), ("Current price (4 Nov 2026)", f"{N['P']} (Nov 3 close {N['nov3']})"),
    ("Terminal value (end-FY30)", f"{N['tvbn']} = {N['m30']} FY30 EBITDA = {N['g0']} perpetual growth; {N['tvp']} of EV"),
    ("Enterprise / equity value", f"{N['evbn']} / {N['eqbn']} (net debt $11.5bn; 142.4mm shares)"),
    ("WACC at beta 0.75 / 0.85 / 1.00", f"{N['wacc75']} / {N['wacc85']} / {N['wacc1']}"),
    ("Value at beta 0.85 / 1.00", f"{N['W85']} ({N['W85up']}) / {N['W1']} ({N['W1up']}), both Holds"),
    ("WACC -50bp / +50bp", f"{N['dn50']} ({N['dn50u']}) / {N['up50']} ({N['up50u']})"),
    (f"Terminal growth {N['gdnr']} / {N['gupr']}", f"{N['gdn']} ({N['gdnu']}) / {N['gup']} ({N['gupu']})"),
    ("The Buy holds while", f"price is under {N['thr']}; beta {N['bbuy']} or less; terminal growth {N['gbe']} or more"),
    ("Market cap / EV", f"{N['mcap']} / {N['mev']}"), ("EV/FY26E EBITDA; P/E FY26 guide; FCF yield", f"{N['evx']}; {N['pe']}; {N['fcfy']}"),
    ("Backlog / revenue; Q3 book-to-bill", f"{N['bl']}; 1.5x"), ("Price vs 52-week high", f"-{N['hi52']}"),
    ("Backup: 11-yr scenarios (beta 0.75)", f"bear {N['bear']} / base {N['base']} / buy {N['buy']}, weighted 25/50/25 = {N['WV']}"),
]
html = ["<h1>Northrop Grumman (NOC): valuation Q&amp;A prep</h1>",
        "<p class='sub'>Updated 5 Nov 2026 for the 10-slide deck. Questions run in slide order. Every number ties to NOC_Valuation_Pitch_2026-11-04.xlsx (Pitch DCF tab). "
        "Answers are written to be said out loud: lead with the number, then the reason.</p>",
        "<h2>Where each slide is covered</h2><table><tr><th>Slide</th><th>Questions</th></tr>"]
html += [f"<tr><td>{t}</td><td>Q{a}-Q{b}</td></tr>" for t, a, b in smap]
html += ["</table>", "<h2>Numbers to know cold</h2><table>"] + [f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows] + ["</table>",
         f"<p class='note'>How to use this: the hardest questions will be on the discount rate and the terminal value (slide 9). Own the weakness out loud: "
         f"the Buy clears the 10% bar by about {N['spare']} a share (roughly {N['cush']}bp of WACC), and at the Nov 3 close it was a Hold. "
         "A presenter who says that first is trusted on everything else.</p>"]
k = 0
for item in QA:
    if item[0] == "H":
        html.append(f"<h2>{item[1]}</h2>")
    else:
        k += 1
        html.append(f"<p class='q'>Q{k}. {item[1]}</p><p class='a'>{item[2]}</p>")
html.append("<h2>Before you present</h2>"
            f"<p class='a'>Re-check the share price, the 10-year and the BBB yield on the day you present. The rating flips to Hold if the price rises above about {N['thr']} "
            "(intrinsic value divided by 1.10). Look up why the stock fell on Nov 4 so you can answer it. The ERP (Damodaran, 1 Nov 2026) and the working-capital "
            "reasoning are written into Inputs column M and the Street tab.</p>")
HTML = "<html><body>" + "".join(html) + "</body></html>"
MEDIA = pymupdf.paper_rect("letter")
WHERE = MEDIA + (50, 50, -50, -56)
story = pymupdf.Story(html=HTML, user_css=CSS)
writer = pymupdf.DocumentWriter(OUT)
more = 1
while more:
    dev = writer.begin_page(MEDIA)
    more, _ = story.place(WHERE)
    story.draw(dev)
    writer.end_page()
writer.close()
doc = pymupdf.open(OUT)
for i, pg in enumerate(doc):
    pg.insert_text((50, MEDIA.height - 30), f"NOC valuation Q&A prep  |  {N['P']} price, {N['PT']} target  |  page {i + 1} of {len(doc)}",
                   fontsize=7.5, fontname="helv", color=(0.35, 0.35, 0.35))
doc.saveIncr()
print(OUT, "pages", len(doc), "questions", k)
for t, a, b in smap:
    print(f"  {t}: Q{a}-Q{b}")
