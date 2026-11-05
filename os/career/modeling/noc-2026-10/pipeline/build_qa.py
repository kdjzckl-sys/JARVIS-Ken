"""NOC valuation Q&A prep as a PDF. Every number comes from the verified workbook (facts.json) or is recomputed here with the same engine."""
import sys, json
from datetime import date
import pymupdf

SCR = sys.argv[1]
OUT = SCR + "/out/NOC_Valuation_QA_Prep_2026-11-04.pdf"
fx = json.load(open(SCR + "/out/facts.json"))
lay = json.load(open(SCR + "/out/pitch_layout.json"))

# ---------- same engine as the workbook (verified to the cent), for the extra sensitivities
rf, erp, kd, tm, px0, sh, debt, cash, tg0 = .0495, .0441, .0605, .21, 550.30, 142.4, 15197, 3744, .025
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365
P = fx["pnow"]


def wacc(b, price=px0):
    E = price * sh; we = E / (E + debt)
    return we * (rf + b * erp) + (1 - we) * kd * (1 - tm)


def dcf(sc, b=.75, w=None, tg=tg0, wc=.05, price=px0):
    w = w if w is not None else wacc(b, price)
    rev, pv = 41954, 0
    for i in range(11):
        r = rev * (1 + sc["g"][i]); ebit = r * sc["m"][i]
        u = ebit * (1 - sc["t"][i]) + r * lay["DA"][i] - r * sc["cx"][i] - r * .0028 - (r - rev) * wc
        pv += u * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5)
        rev = r
    tv = u * (1 + tg) / (w - tg)
    return (pv + tv / (1 + w) ** (stub + 10) - debt + cash) / sh


SC = lay["scen"]


def weighted(**k):
    return .25 * dcf(SC["Bear"], **k) + .5 * dcf(SC["Base"], **k) + .25 * dcf(SC["Buy case"], **k)


W75 = fx["weighted"]["0.75"]
assert abs(weighted() - W75) < .01, (weighted(), W75)
w75 = wacc(.75)
x = dict(
    w_up50=weighted(w=w75 + .005), w_dn50=weighted(w=w75 - .005),
    w_g20=weighted(tg=.02), w_g30=weighted(tg=.03),
    w_wc39=weighted(wc=.39), w_now_weights=weighted(price=P),
    base_wc39=dcf(SC["Base"], wc=.39),
)
lo, hi = .3, 1.3
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if weighted(b=mid) > P else (lo, mid)
x["beta_implied"] = (lo + hi) / 2
x["wacc_implied"] = wacc(x["beta_implied"])
lo, hi = .005, .04
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if weighted(tg=mid, b=1.0) < P else (lo, mid)
x["g_implied_b1"] = (lo + hi) / 2
lo, hi = .3, 1.3
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if weighted(b=mid) > 1.1 * P else (lo, mid)
x["beta_buy"] = (lo + hi) / 2
x["eq_w"] = (dcf(SC["Bear"]) + dcf(SC["Base"]) + dcf(SC["Buy case"])) / 3
_E = px0 * sh; _we = _E / (_E + debt)
x["w_erp379"] = weighted(w=_we * (rf + .75 * .0379) + (1 - _we) * kd * (1 - tm))

S = fx["scen"]; d5 = fx["dcf5"]; st = fx["street"]
sv = lambda n, b: S[n][b]["vps"]
up = lambda v: v / P - 1
m = lambda v: f"${v:,.2f}"
m0 = lambda v: f"${v:,.0f}"
pc = lambda v, d=1: f"{v * 100:+.{d}f}%"
p = lambda v, d=1: f"{v * 100:.{d}f}%"

KE75, KE1 = rf + .75 * erp, rf + erp
num = dict(
    P=m(P), WV=m(W75), WVup=pc(up(W75)), PT=m(fx["pt"]["0.75"]), PTup=pc(up(fx["pt"]["0.75"])), TSR=pc(fx["tsr"]["0.75"]),
    bear=m(sv("Bear", "0.75")), bearup=pc(up(sv("Bear", "0.75"))), base=m(sv("Base", "0.75")), baseup=pc(up(sv("Base", "0.75"))),
    buy=m(sv("Buy case", "0.75")), buyup=pc(up(sv("Buy case", "0.75"))),
    W85=m(fx["weighted"]["0.85"]), W85up=pc(up(fx["weighted"]["0.85"])), W1=m(fx["weighted"]["1.0"]), W1up=pc(up(fx["weighted"]["1.0"])),
    wacc75=p(fx["wacc"]["0.75"], 2), wacc85=p(fx["wacc"]["0.85"], 2), wacc1=p(fx["wacc"]["1.0"], 2), ke75=p(KE75, 2), ke1=p(KE1, 2),
    perp=m(d5["perp"]), perpup=pc(up(d5["perp"])), exit=m(d5["exit"]), exitup=pc(up(d5["exit"])), ex135=m(d5["exit135"]), ex155=m(d5["exit155"]),
    pg2=m(d5["perp_g2"]), pg3=m(d5["perp_g3"]), implg=p(d5["impl_g"], 2), implx=f"{d5['impl_x']:.1f}x",
    med=m0(st["Median"]), mean=m(st["Mean"]), rr=f"{(fx['pt']['0.75'] - P) / (P - sv('Bear', '0.75')):.1f}x",
    xm_lo=f"{min(S[n]['0.75']['xm'] for n in S):.1f}x", xm_hi=f"{max(S[n]['0.75']['xm'] for n in S):.1f}x",
    tvp_lo=p(min(S[n]['0.75']['tvp'] for n in S), 0), tvp_hi=p(max(S[n]['0.75']['tvp'] for n in S), 0),
    up50=m(x["w_up50"]), dn50=m(x["w_dn50"]), up50u=pc(up(x["w_up50"])), dn50u=pc(up(x["w_dn50"])),
    g20=m(x["w_g20"]), g30=m(x["w_g30"]), wc39=m(x["w_wc39"]), wc39u=pc(up(x["w_wc39"])), nowW=m(x["w_now_weights"]),
    bimp=f"{x['beta_implied']:.2f}", wimp=p(x["wacc_implied"], 2), gimp=p(x["g_implied_b1"], 2),
    bbuy=f"{x['beta_buy']:.2f}", eqw=m(x["eq_w"]), eqwu=pc(up(x["eq_w"])), g20u=pc(up(x["w_g20"])), g30u=pc(up(x["w_g30"])),
    pens=m(st["Net pension surplus, after 21% tax ($/share)"]),
    evx=f"{fx['summary']['EV / FY26E EBITDA (model)']:.1f}x", pe=f"{fx['summary']['P/E on FY26 EPS guidance midpoint']:.1f}x",
    fcfy=p(fx["summary"]["FCF yield on FY26 guidance midpoint"]), dy=p(fx["summary"]["Dividend yield (next 12 months)"]),
    bl=f"{fx['summary']['Backlog / FY26E revenue']:.1f}x", hi52=pc(fx["summary"]["Price vs 52-week high"], 0),
    mcap=f"${fx['summary']['Market capitalisation ($mm)'] / 1000:,.1f}bn", ev=f"${fx['summary']['Enterprise value ($mm)'] / 1000:,.1f}bn",
)

QA = []


def sec(title):
    QA.append(("H", title))


def q(question, answer):
    QA.append(("Q", question, answer))


N = num
sec("1. The call")
q("Give me the pitch in 30 seconds.",
  f"Buy NOC. Intrinsic value is {N['WV']}, {N['WVup']} above today's {N['P']}, and the 12-month target is {N['PT']}. "
  f"The stock is {N['hi52'].lstrip('-')} below its 52-week high while estimates went up in October. B-21 and Sentinel keep growth above GDP well past 2030, "
  "and our value doesn't need the multiple to expand.")
q("How did you get the price target?",
  f"Three 11-year DCF cases (bear {N['bear']}, base {N['base']}, buy {N['buy']}) weighted 25/50/25 give intrinsic value of {N['WV']}. "
  f"Rolled forward one year at the {N['ke75']} cost of equity and net of about $10 of dividends, that's {N['PT']}. "
  f"That's within $2 of the broker median of {N['med']}, even though we got there with a different method.")
q("Why is the rating based on intrinsic value and not the 12-month target?",
  f"Because a stock at exactly fair value still earns its cost of equity, about 8%, over a year. Rating on the rolled-forward target would flatter the call. "
  f"The rule is BUY if intrinsic value is at least 10% above the price. We're at {N['WVup']}.")
q("Why weight the scenarios 25/50/25?",
  "It's a judgment: the base case is twice as likely as either tail. The bear case is a real budget slowdown (Barclays' view). The buy case needs the B-21 and "
  f"Sentinel ramps to hold 6% growth through 2032. Weighting them equally gives {N['eqw']} ({N['eqwu']}), "
  "just above the 10% bar for a Buy.")
q("What's the upside versus the downside?",
  f"Upside to the target is {N['PTup']}. The bear case is {N['bear']}, which is {N['bearup']}. That's a reward-to-risk of about {N['rr']}, and the bear case already assumes "
  "growth slows from FY28, margins stay flat and tax rises to 21%.")
q("Why now?",
  f"The price fell {N['hi52'].lstrip('-')} from the high while fundamentals improved: Q3 beat, 2026 EBIT and EPS guidance raised, record backlog of $109.6bn, book-to-bill of 1.5x. "
  "In the next 12 months the catalysts are FY27 appropriations after the midterms, Sentinel Milestone B, and B-21 entering service in 2027.")
q("What changed since your October 1 first review?",
  f"Five things. The stock is up 9% ($482.00 to {N['P']}), including 4.6% on Q3 day. Q3 beat on margins (segment 12.1%), backlog hit a record $109.6B, and 2026 EPS guidance was "
  "raised for the second time this year. NOC gave a first 2027 outlook of 5% to 7% sales growth with 2028 accelerating. The 10-year fell from 5.24% to 4.95%. And the FY27 budget "
  "was pushed past the midterms. Be upfront that about $33 of our value comes from lower rates: at October 1 rates the weighted value would be $557, which is a Hold.")
q("Why not just use the Street median?",
  f"Price targets aren't a valuation, they're opinions about multiples. Five of the six brokers use forward FCF or EBITDA multiples and one uses P/E. None of them uses a perpetuity DCF. "
  f"We built cash flows from sources and then checked our answer against them. The fact that we land near the {N['med']} median is a cross-check, not the method.")

sec("2. Discount rate (expect the hardest questions here)")
q("What WACC do you use and how is it built?",
  f"{N['wacc75']}. Cost of equity is {N['ke75']} (4.95% risk-free plus beta 0.75 times a 4.41% equity risk premium). Pre-tax cost of debt is 6.05% (the BBB yield), "
  "taxed at 21%. Weights are market values: equity at the share price times 142.4mm diluted shares, and $15.2bn of debt. That's about 84% equity and 16% debt.")
q("Why a beta of 0.75?",
  "It's NOC's published beta (Infront Analytics, 0.62 against the Dow) after the standard Blume adjustment (0.67 x raw + 0.33), which is the same adjustment Bloomberg uses. "
  "It sits between the defense-prime peer average of 0.45 (Blume-adjusted, from our own 5-year regressions) and Damodaran's industry beta of 1.00.")
q("Damodaran's industry beta is 1.00. Why not use it?",
  "That industry is 79 companies, and a lot of them are commercial aerospace names whose revenue follows airline cycles. NOC's revenue is mostly US government budget, which doesn't move with GDP. "
  f"We show 1.00 anyway. At 1.00 the weighted value is {N['W1']} ({N['W1up']}) and the call becomes a Hold. We're not hiding that.")
q("Your regression beta for NOC is negative. Doesn't that say NOC has almost no market risk?",
  "No. That's why we don't use it. NOC's 5-year monthly beta is -0.13 with an R-squared of 1%. The peers are no better (LMT +0.07, GD +0.30, LHX +0.47, HII +0.17, all R-squared 8% or less). "
  "Those regressions explain almost nothing, because defense stocks move on budgets and program news, not the market. A number with that little explanatory power can't set a discount rate.")
q("Isn't 0.75 just a number picked to get a Buy?",
  "Here's the market's own evidence. JPM and Wells Fargo value NOC at 22x FCF, a 4.5% FCF yield. At 2.5% growth that implies a cost of equity of about 7.05%, or a beta of about 0.48. "
  f"So 0.75 is more conservative than how the Street already prices the stock. And today's {N['P']} price implies a beta of {N['bimp']} (WACC {N['wimp']}) on our scenarios.")
q("What happens to the call if beta is 0.85?",
  f"Weighted value is {N['W85']} ({N['W85up']}), WACC {N['wacc85']}. That's a Hold under our rule. The Buy needs a beta of about {N['bbuy']} or below, and we say so up front.")
q("How sensitive is the value to WACC?",
  f"Very. Our WACC is {N['wacc75']}. Cut it 50bp and the weighted value is {N['dn50']} ({N['dn50u']}); add 50bp and it's {N['up50']} ({N['up50u']}), which is a Hold. "
  "The discount rate matters more than any single operating assumption, and the Buy has about 30-40bp of WACC cushion.")
q("Where does the 4.41% equity risk premium come from?",
  "Damodaran's implied ERP for the S&P 500 on 1 November 2026, the same month as our valuation date. It's the version computed from trailing-12-month cash returns adjusted to a sustainable "
  f"payout (his monthly file, ERPbymonth.xlsx). His plain trailing-12-month number for the same date is 3.79%; using that would lift our value to {m(x['w_erp379'])}. "
  "We use the higher premium on purpose: it's the conservative choice.")
q("Why the 10-year Treasury at 4.95% and the BBB yield at 6.05%?",
  "Both are FRED closes on 3 Nov 2026 (DGS10 and the ICE BofA BBB effective yield), the same date as the share price. NOC's debt is rated in the BBB category, so the BBB index is a fair "
  "marginal cost of new debt. It's higher than NOC's embedded cost, which is the conservative direction.")
q("Why 21% tax in WACC but 13-19% on EBIT?",
  "The debt tax shield is worth the statutory marginal rate, 21%. The tax on operating profit is the effective rate NOC actually pays (13.4% in Q3, 16-17.5% in FY24-25), "
  "because of R&D credits and FDII. We let it drift up to 19% in the base case and 21% in the bear.")

sec("3. Terminal value")
q("Why 2.5% perpetual growth?",
  "Roughly long-run inflation plus a little real growth, and below nominal GDP. The terminal year is FY36, after the B-21 and Sentinel ramps, so we treat NOC as a mature company by then. "
  f"At 3.0% the weighted value is {N['g30']} ({N['g30u']}). At 2.0% it's {N['g20']} ({N['g20u']}), which is a Hold. Growth this far out is a big lever.")
q("How much of the value is terminal value?",
  f"{N['tvp_lo']} to {N['tvp_hi']} of EV in the 11-year scenarios. In the 5-year model it's about 80%, which is one of the reasons we extended the forecast: more of the value comes from cash flows we can see.")
q("What multiple does your terminal value imply?",
  f"{N['xm_lo']} to {N['xm_hi']} FY36 EBITDA at beta 0.75. NOC trades at about {N['evx']} FY26E EBITDA today, so we're assuming the multiple comes down, not up.")
q("Your 5-year DCF gives two very different answers. Why?",
  f"Perpetuity growth gives {N['perp']} ({N['perpup']}); a 14.5x exit gives {N['exit']} ({N['exitup']}). They disagree because the 14.5x exit implies {N['implg']} growth forever at an 8.6% WACC, "
  f"and the 2.5% perpetuity implies only a {N['implx']} exit. The 5-year model stops in 2030 and uses beta 1.00. The 11-year scenarios fix both problems, so that's what the call is based on.")
q("Why extend the forecast to 11 years?",
  "NOC's biggest programs don't peak by 2030. The February 2026 deal raises B-21 capacity by 25% and a new Palmdale line is being built. Sentinel reaches operational capability in the early 2030s. "
  "A 5-year model forces growth from 7% to 2.5% overnight in 2031, which isn't how a business with $110bn of backlog behaves.")
q("Is a 12.2-12.4% EBIT margin by FY36 realistic?",
  "It's 11.5% in FY30 (UBS) plus 15bp a year. UBS models about 20bp a year through 2030, so we're slower than that. B-21 moves from low-margin early production to full rate, "
  "which is where margins on a program normally expand. The bear case keeps margins flat at 10.8% for the whole period.")

sec("4. Growth")
q("Where do the FY26-30 revenue numbers come from?",
  "FY26 is the midpoint of guidance ($43.75-44.25bn). FY27 is the 6% midpoint of the 5-7% guide. FY28 is the average of JPM (6.6%) and UBS (7.5%), because NOC says 2028 accelerates. "
  "FY29-30 come from UBS (8.2%, 7.1%), the only broker that forecasts that far.")
q("Why hold 6% growth through 2032 in the buy case?",
  "B-21 capacity is up 25%, backed by $4.5bn of reconciliation money, and NOC is putting in $2.5bn of its own over 2027-29. Sentinel goes from Milestone B (end-2026) toward operations in the early 2030s. "
  "NATO allies have committed to 5% of GDP by 2035. The FY27 request has discretionary spending up 28%. The buy case is still only 25% of the weighting.")
q("What if the defense budget slows after the midterms?",
  f"That's the bear case: growth of 5%, 4% and 3.5% in FY28-30, fading to 2.5%, with flat margins. It's worth {N['bear']} ({N['bearup']}). "
  "FY27 appropriations and the $350bn reconciliation request have been deferred past the midterms. That's our main risk and the first kill condition.")
q("What about a continuing resolution?",
  "A CR freezes new program starts and funding increases, which delays the ramp rather than cancelling it. B-21 and Sentinel are nuclear-triad priorities, which have historically been protected. "
  "If a CR runs through most of 2027, we exit (kill condition).")
q("How exposed is NOC to Golden Dome?",
  "We don't put any explicit Golden Dome revenue in the model. About $17.5bn of FY27 Golden Dome funding is requested mostly through reconciliation, which is the part of the budget most at risk. "
  "So it's upside if it comes, not something our value depends on.")
q("How much of revenue is covered by backlog?",
  f"Backlog is $109.6bn, about {N['bl']} FY26E revenue, and Q3 book-to-bill was 1.5x. All four segments have a trailing book-to-bill above 1.1x (Deutsche Bank).")
q("Barclays says NOC is underexposed to missiles, the DoW's top priority. Response?",
  "Fair point: weapons are about 8% of sales today. But they're growing faster than the company, solid rocket motor capacity has already doubled, and NOC is going after second-source positions "
  "on GMLRS, PrSM and PAC-3 (UBS). The thesis rests on B-21 and Sentinel, not missiles. Barclays' slowdown view is in our bear case, at 25%.")
q("What about new entrants like Anduril?",
  "They compete for new, smaller, attritable programs. NOC's value sits in sole-source franchises (B-21, Sentinel, strategic space) with decades-long production and sustainment tails. "
  "New entrants are a risk to the growth options, not to the core backlog.")

sec("5. Margins, cash flow and accounting")
q("How do you treat B-21 losses?",
  "Through the EBIT margin path, which includes B-21's low early-production margins. UBS expects B-21 dilution in Aeronautics to peak in 2027 and expand after. "
  "The real risk is another charge (the 2023 one was $1.56bn). A new charge over $500mm is a kill condition.")
q("What about fixed-price contract risk generally?",
  "It's the main reason we don't use a near-zero beta. NOC carries real program risk the market regressions don't capture. We handle it with the bear case and a beta well above the regressions.")
q("How do you treat the pension?",
  "EBIT already excludes the non-operating FAS pension income (about $0.5bn a year), so cash flows don't count it. In the bridge we also leave out the funded status. "
  f"The plans were net overfunded by about $2.06bn at FY25 ({N['pens']}/share after tax), so leaving it out is conservative.")
q("Why treat stock-based compensation as a cash cost?",
  "SBC is real dilution. Expensing it in cash flow (0.28% of revenue) means we don't also need to dilute the share count for future grants. It's the more conservative of the two standard treatments.")
q("Capex looks high. Why?",
  "4.5% of revenue in FY27-28 reflects the roughly $400mm 2027 step-up (UBS, Deutsche Bank) and NOC's $2.5bn B-21 investment over 2027-29. It eases to 3.8% by FY35, still above D&A of 3.7%, so the business keeps reinvesting.")
q("Working capital at 5% of revenue growth looks light against history.",
  "It's actually conservative against history. On NOC's balance sheets, non-cash working capital went from +$115mm in 2019 to -$2.46bn in 2025 while revenue grew $8.1bn: "
  "growth released cash, about -32% of each revenue dollar added, because customer advances rose from $2.24bn to $4.09bn. We don't assume that repeats, and the B-21 ramp is building "
  "inventory ($0.8bn in 2021 to $1.5bn in 2024), so we assume a small 5% investment. The 39% figure some people quote comes from just two cash-flow years, and FY25's $0.9bn revenue increase "
  f"distorts it. Even at 39% the weighted value is {N['wc39']} ({N['wc39u']}), which would be a Hold.")
q("Do your cash flows tie to guidance?",
  "They come in under it, which is the conservative side. Our FY27 unlevered FCF is about $3.5bn, the same as NOC's guided FCF of $3.3-3.7bn even though guidance is after interest. "
  "Add back about $0.5bn of after-tax interest and guidance implies roughly $4.0bn before interest. Most of the gap is SBC treated as cash and items we don't model. "
  "Deutsche Bank's 2030 FCF of $5.0bn against consensus $4.6bn shows where the bullish out-year debate is.")

sec("6. Balance sheet and the equity bridge")
q("What's in net debt?",
  "$15.2bn of debt (current $0.76bn plus noncurrent $14.4bn) less $3.7bn cash, both from the Q3 2026 10-Q. Net debt is about $11.5bn, roughly 1.8x FY26E EBITDA.")
q("Why not include leases as debt?",
  "Operating lease cost already sits in EBIT, so the cash flows are after rent. Adding the $2.19bn lease liability as debt would count it twice unless we also added rent back to EBITDA. It nets out to roughly zero.")
q("What share count do you use, and what about buybacks?",
  "142.4mm diluted (Q3 weighted average). Buybacks dropped from $1.62bn in FY25 to $68mm in the first nine months of 2026 because cash is going into B-21 capacity. "
  "We don't model future buybacks, so a restart would add to per-share value.")

sec("7. Multiples and the Street")
q("How does NOC look on multiples?",
  f"About {N['evx']} FY26E EV/EBITDA, {N['pe']} P/E on FY26 guidance, a {N['fcfy']} FCF yield and a {N['dy']} dividend yield. That's against a 52-week range of $470 to $774. "
  "UBS calls it an out-of-favor stock trading at a relative discount.")
q("If the 5-year exit-multiple DCF gives +25%, why not lead with that?",
  "Because it assumes the market pays 14.5x EBITDA for NOC forever, which works out to about 4.5% perpetual growth. That's the most aggressive number in the file. "
  "Our 11-year scenarios assume a lower terminal multiple and still give a Buy, which is a stronger argument.")
q("JPM rates it Neutral and calls the valuation elevated. Response?",
  f"JPM's own target is $605, 15% above today's {N['P']}. The 'elevated' comment refers to where the stock traded before the 32% drawdown. Bloomberg shows 16 Buys, 9 Holds and 1 Sell.")
q("Barclays has a $430 target. Why are they wrong?",
  "They might not be, and that's our bear case. Barclays uses 15.7x FY27E P/E ex-pension, with lower growth and margin assumptions. We take that seriously and weight it 25%. "
  "Where we differ is duration: Barclays doesn't credit the 2030s production tail.")

sec("8. Model integrity")
q("How do you know the model is right?",
  "Every check row is zero (weights sum, WACC above growth, grid centres equal the DCF). An audit script shows 0 formula errors. And every headline number was recomputed independently in Python "
  "from the typed inputs and matches to the cent. Every typed input has a source in column M.")
q("Did you find any errors in the original model?",
  "Yes. The exit-multiple terminal value was multiplying FY30 EBITDA by the 2.5% growth rate instead of the 14.5x multiple, which showed $21.49 a share. The same wrong cell fed the sensitivity grid, "
  "so the check showed zero even though both were wrong. It's fixed and logged in the Notes tab.")
q("Why are your inputs dated 3 November but the price is 4 November?",
  f"Rates and the BBB yield are FRED closes, which post a day late, so 3 November is the last date we have a full set for. Upside is measured against the latest price, {N['P']}. "
  f"Re-weighting WACC at 4 November's price moves the weighted value to {N['nowW']}, a few dollars.")
q("What isn't verified?",
  "Every input that moves the value is sourced: SEC XBRL, FRED, Damodaran, Yahoo and the broker notes. The only typed line not tied to XBRL is the historical cash-flow "
  "working-capital change, which feeds a ratio row on the DCF tab, not the forecast.")

sec("9. Risks and what changes our mind")
q("What would make you sell?",
  "Any one of: FY27 defense appropriations below FY26 or a CR through most of 2027; a new B-21 or Sentinel charge over $500mm; 2028 growth guidance that doesn't accelerate above 5-7%; "
  f"or the price breaking below the bear value of about {N['bear']}.")
q("What's the single biggest risk?",
  "Washington. The appropriations and reconciliation money for FY27 was pushed past the midterms, and NOC's revenue is almost all US government. "
  "Second is execution on fixed-price development programs.")
q("What are you most likely wrong about?",
  "The discount rate. If the right beta is closer to 1.00 than 0.75, this is a Hold. That's why we show the full grid instead of one number.")

sec("10. Curveballs")
q("What is the current price implying?",
  f"On our scenarios, {N['P']} implies a beta of {N['bimp']} (WACC {N['wimp']}). At beta 1.00 it implies {N['gimp']} perpetual growth. "
  "In plain English: the market is pricing NOC as close to market-risk with modest long-term growth. We think both are too low for a company with a 2.5x backlog-to-revenue ratio.")
q("What is the market missing?",
  "How long the growth lasts. Consensus out-year numbers fade after 2030. B-21 capacity expansion, Sentinel production and NATO spending all run into the mid-2030s.")
q("If rates rise 50bp, what happens?",
  f"Roughly the WACC +50bp case: weighted value {N['up50']} ({N['up50u']}). The Buy goes away and it's a Hold. A long-duration story is rate-sensitive, and we'd say that plainly.")
q("Isn't a stock down 32% a value trap?",
  "A value trap is a stock that gets cheaper while the fundamentals get worse. Here guidance, estimates and backlog all went up while the price fell. The drawdown is a valuation reset, not a deteriorating business.")
q("Some funds can't own defense stocks. Does that matter?",
  "ESG exclusions narrow the buyer base, which can keep the multiple lower. That's part of why we don't assume multiple expansion. The policy trend since 2022 has been toward treating defense as part of security and resilience.")
q("What's your one-line answer if someone says 'just tell me the number'?",
  f"{N['WV']} intrinsic value today, {N['PT']} 12-month target, {N['WVup']} upside. It's a Buy if beta is {N['bbuy']} or below; it's a Hold at 0.85 or 1.00.")

# ---------- HTML
CSS = """
body { font-family: sans-serif; font-size: 9.5pt; color: #1a1a1a; }
h1 { font-size: 20pt; color: #1F3864; margin: 0 0 2pt 0; }
h2 { font-size: 12.5pt; color: #FFFFFF; background-color: #1F3864; padding: 3pt 5pt; margin: 12pt 0 5pt 0; }
h3 { font-size: 11pt; color: #1F3864; margin: 8pt 0 3pt 0; }
p.sub { color: #595959; font-size: 9pt; margin: 0 0 8pt 0; }
p.q { font-weight: bold; color: #1F3864; margin: 7pt 0 1pt 0; }
p.a { margin: 0 0 2pt 10pt; }
table { border-collapse: collapse; width: 100%; margin: 3pt 0 6pt 0; }
td, th { border: 1px solid #BFBFBF; padding: 2pt 4pt; font-size: 9pt; }
th { background-color: #F2F2F2; text-align: left; }
td.r { text-align: right; }
p.note { color: #595959; font-size: 8.5pt; }
"""
rows = [
    ("Rating", "<b>BUY</b> (intrinsic value at least 10% above price)"), ("Intrinsic value (weighted, beta 0.75)", f"{N['WV']} ({N['WVup']})"),
    ("12-month price target", f"{N['PT']} ({N['PTup']}); expected total return {N['TSR']}"), ("Current price (4 Nov 2026)", N["P"]),
    ("Bear / Base / Buy case (beta 0.75)", f"{N['bear']} / {N['base']} / {N['buy']}"), ("Weighted value at beta 0.85 / 1.00", f"{N['W85']} ({N['W85up']}) / {N['W1']} ({N['W1up']})"),
    ("WACC at beta 0.75 / 0.85 / 1.00", f"{N['wacc75']} / {N['wacc85']} / {N['wacc1']}"), ("5-yr DCF: perpetuity / exit 14.5x (beta 1.00)", f"{N['perp']} / {N['exit']}"),
    ("Broker targets: low / median / high", f"$430 / {N['med']} / $698 (6 brokers)"), ("Market cap / EV", f"{N['mcap']} / {N['ev']}"),
    ("EV/FY26E EBITDA; P/E FY26 guide; FCF yield", f"{N['evx']}; {N['pe']}; {N['fcfy']}"), ("Backlog / revenue; book-to-bill Q3", f"{N['bl']}; 1.5x"),
    ("Price vs 52-week high", N["hi52"]), ("Price-implied beta on our scenarios", f"{N['bimp']} (WACC {N['wimp']})"),
]
html = ["<h1>Northrop Grumman (NOC): valuation Q&amp;A prep</h1>",
        "<p class='sub'>Prepared 4 Nov 2026. Every number ties to NOC_Valuation_Pitch_2026-11-04.xlsx. Answers are written to be said out loud: lead with the number, then the reason.</p>",
        "<h2>Numbers to know cold</h2><table>"]
html += [f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows]
html += ["</table>",
         f"<p class='note'>How to use this: the hardest questions will be on the discount rate (section 2). Own the weakness out loud. The Buy needs a beta of about {N['bbuy']} or less "
         "(about 30-40bp of WACC cushion); at 0.85 or 1.00 it's a Hold. A presenter who says that first is trusted on everything else.</p>"]
n = 0
for item in QA:
    if item[0] == "H":
        html.append(f"<h2>{item[1]}</h2>")
    else:
        n += 1
        html.append(f"<p class='q'>Q{n}. {item[1]}</p><p class='a'>{item[2]}</p>")
html.append("<h2>Before you present</h2>"
            "<p class='a'>Re-check the share price, the 10-year and the BBB yield on the day you present. The rating flips to Hold if the price rises above about $537 "
            "(intrinsic value divided by 1.10). The ERP (Damodaran, 1 Nov 2026) and the working-capital reasoning are now written into Inputs column M and the Street tab.</p>")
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
print(OUT, "pages", len(doc), "questions", n)
print(json.dumps({k: v for k, v in num.items() if k in ("bimp", "wimp", "gimp", "up50", "dn50", "g20", "g30", "wc39", "nowW", "W85", "W1")}))
doc.close()
