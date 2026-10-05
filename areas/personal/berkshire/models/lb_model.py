# LandBridge (NYSE: LB) four-stream DCF, head-to-head with TPL. Berkshire round 1, 2026-10-05.
# Deterministic: no network, no randomness. Run:  python lb_model.py   (from any directory)
# $M unless noted. Valuation date 2026-10-05. Same hurdle framework as STRL / IESC / TPL:
# probability-weighted value @10/12/14%, buy price = 10%+ margin of safety, Lane-4 hold-forever test.
#
# PRIMARY INPUTS (SEC EDGAR, CIK 1995807; all re-pulled 2026-10-05):
#  Q2-26 10-Q / EX-99.1: revenue $66.84M = surface use royalties $25.57M (incl. related party $13.04M),
#    easements & other surface $26.60M (RP $6.66M), resource sales $6.28M, resource royalties $4.82M, O&G royalties $3.57M.
#    H1-26: SUR $47.80M, easements $41.37M (incl. $2.58M PowerBridge option fee, Q1), resource sales $11.71M,
#    resource royalties $10.36M, O&G $6.55M. H1 Adj. EBITDA $104.6M (89% margin). Cash costs ex-SBC H1 ~$13.2M.
#  Easement revenue is recognized UP FRONT at execution (FY25 10-K rev-rec note): lumpy, tied to new infrastructure build.
#  8-K 2026-09-22 EX-99.2: Sept-26 acquisitions, >24,000 acres for $261.2M, seller-estimated EBITDA $26.8M (unaudited);
#    as-adjusted 6/30 net debt $768.7M; Covenant EBITDA as-adjusted $232.6M; net leverage 3.3x.
#  8-K 2026-10-01: $125M add-on 6.25% notes due 2030 at 99.375% closed (repays revolver; net debt ~unchanged).
#  13D/A 2026-08-11: LandBridge Holdings (Five Point) 47,168,908 OpCo units/Class B; 47,430,928 OpCo units total ex-LB;
#    Class A 28,404,484 (8/5) + 1,250,000 (LBH redemption, Form 144 2026-08-07) = 29,654,484. RSUs unvested 535,469 (10-Q).
#  Sharecount: Class A + Class B are 1:1 economically (Up-C). No tax receivable agreement found in 10-K / proxy.
#
# TAX: LB pays corporate tax only on its ~38% OpCo share (Q2-26 ETR 11.2% consolidated). LBH's share is taxed at the
#   partner level and funded by OpCo tax distributions ($14.7M H1-26). For per-unit value comparable with TPL (21.1%),
#   every OpCo dollar is taxed at a full corporate-equivalent 22% (federal 21% + Texas margin). One subsidiary is a REIT
#   (10-K) which could lower this; not credited (unquantified).
import os, sys

SH_DIL = 29.654484 + 47.430928 + 0.535469      # Class A + Class B (OpCo units) + unvested RSUs, millions
PRICE = 83.79                                   # 2026-10-02 close (Yahoo chart API); intraday 10-05 $83.4-83.6
TAX = 0.22
NET_DEBT_ASADJ = 768.7                          # 6/30 as-adjusted for Sept acquisitions + notes (8-K 9/22 EX-99.2)
Q3_FCF_EST = 50.0                               # ROUND 3 AUDIT (A2): Q1 $40.9M had no coupon; Q2 $40.2M was after a $16.1M
                                                # semi-annual coupon (Jun/Dec). Q3 carries no coupon -> ~$50M (was $45M).
Q3_OUTFLOWS = 0.12 * 77.1 + 8.1                 # Sept dividend+OpCo distribution ($0.12/unit) + $8.1M tax distribution (10-Q)
NET_DEBT = NET_DEBT_ASADJ - Q3_FCF_EST + Q3_OUTFLOWS   # ~ $741M estimated at 9/30/26
GROSS_DEBT = 783.7                              # as-adjusted gross debt (EX-99.2); refinancing leaves it ~unchanged
INT_RATE = 0.062                                # 6.25% notes; revolver SOFR+1.75-2.75%

# Base-year (run-rate entering Q4-26), $M/yr
BASE_STREAMS = dict(
    pw=105.0,    # surface use royalties: produced-water handling, skim oil, waste reclamation (Q2-26 x4 = $102.3M; Q3 'slower growth')
    eas=72.0,    # easements & other surface: H1-26 ex-option fee $38.8M x2 = $77.6M; Q2 spike normalized to ~$72M
    res=44.0,    # brackish water sales + caliche + sand/brackish royalties (H1-26 $22.1M x2); volumes -17% to -19% y/y
    og=13.0,     # O&G royalties (H1-26 $6.55M x2), before acquired minerals
    acq=26.8,    # Sept-26 acquisitions, seller-estimated EBITDA (unaudited) - entered as an EBITDA stream, no extra cost
    spd=0.0,     # ROUND 2: Speedway (WaterBridge) produced water into LB Central Basin Platform pore space; set per scenario below
)
# ROUND 2: Speedway Phase I (WBI 10-K FY25 + 10-Q Q2-26): 500,000 bpd to 'out-of-basin pore space in the Central Basin
#  Platform owned by LandBridge'; first volumes accepted July 2026. Phase II open season (+500,000 bpd) launched 2026-02-23.
#  LB economics: $4-6M/yr per 100,000 bpd incl. skim oil (LB 10-K) -> Phase I full = $20-30M/yr gross. Net of barrels that
#  would otherwise have landed on LB acreage anyway (unknown; 40% assumed cannibalized in base), entered as a 2027 level:
SPD_2027 = {'BEAR': 8.0, 'BASE': 15.0, 'BULL': 22.0, 'BLUE': 40.0}   # BLUE assumes Phase II sanctioned and ~60% incremental
SPD_Q4 = 8.0                                                          # Q4-26 run-rate ramping (assumption)
CASH_COST = 27.0      # resource-sales expense + O&M + G&A ex-SBC (H1-26 $13.2M x2, + growth); +5%/yr
RSU_COST = 9.0        # RSU SBC (dilutive, real cost). LBH Management Unit SBC ($36M/yr) is borne by LBH, not LB: excluded.
CAPEX = 4.0           # FY25 capex ~$4.2M TTM (stockanalysis), +2%/yr
DDA_TAX = 17.0        # tax-deductible D&A incl. intangible amortization (Q2-26 $4.4M x4)

# Scenario: growth (2027-31, 2032-36); terminal treatment per stream
SCEN = {
 'BEAR': dict(pw=(0.02, -0.02, ('run', -0.06, 40)), eas=(-0.05, -0.02, ('perp', 0.0)), res=(-0.08, -0.05, ('run', -0.15, 20)),
              og=(-0.05, -0.06, ('run', -0.08, 30)), acq=(0.0, -0.02, ('perp', -0.01)), spd=(0.0, -0.02, ('run', -0.06, 40))),
 'BASE': dict(pw=(0.08, 0.03, ('run', -0.04, 40)), eas=(0.03, 0.02, ('perp', 0.015)), res=(0.0, -0.02, ('run', -0.10, 20)),
              og=(0.0, -0.03, ('run', -0.06, 30)), acq=(0.03, 0.02, ('perp', 0.01)), spd=(0.03, 0.02, ('run', -0.04, 40))),
 'BULL': dict(pw=(0.12, 0.05, ('run', -0.02, 40)), eas=(0.08, 0.04, ('perp', 0.02)), res=(0.04, 0.0, ('run', -0.08, 20)),
              og=(0.03, 0.0, ('run', -0.04, 30)), acq=(0.06, 0.03, ('perp', 0.02)), spd=(0.05, 0.03, ('run', -0.02, 40))),
 'BLUE': dict(pw=(0.16, 0.07, ('run', -0.01, 40)), eas=(0.12, 0.06, ('perp', 0.025)), res=(0.06, 0.02, ('run', -0.06, 20)),
              og=(0.05, 0.02, ('run', -0.03, 30)), acq=(0.08, 0.04, ('perp', 0.025)), spd=(0.06, 0.04, ('run', -0.01, 40))),
}
# Digital-infrastructure optionality, $/unit (not modelable from contracts). Calibration (round 1, my estimate):
#  PLP lease = $8M/yr on ~2,000 acres once construction starts (+$2M/yr in development; DEF 14A 2026). Base = two
#  PLP-like campuses (~$20M/yr from 2029, 2.5% esc.) = ~$2/unit after tax at 10%, plus water/power-revenue share -> $4.
#  Bull = five campuses at $15M/yr (~10 GW pipeline) ~ $8-10. Blue = ten campuses at $25M/yr ~ $25.
OPTION = {'BEAR': 0.0, 'BASE': 4.0, 'BULL': 10.0, 'BLUE': 25.0}
WEIGHT = {'BEAR': .20, 'BASE': .45, 'BULL': .25, 'BLUE': .10}
HURDLES = (0.10, 0.12, 0.14)

# ROUND 3 AUDIT LOG (all changes commented where made):
#  A1 share count 77.62M incl. 0.535M unvested RSUs: kept (conservative vs 77.09M basic).
#  A2 Q3-26 FCF estimate raised $45M -> $50M (no coupon in Q3). Effect ~+$0.06/unit.
#  A3 'acq' stream is EBITDA, not revenue: printed revenue overstates by its cost base (unknown); value unaffected.
#  A4 tax 22% on all OpCo income: sensitivity added (15% / 22% / 26%).
#  A5 easements carried as a +1.5% perpetuity although recognized up front on NEW build: runoff variant added.
#  A6 discounting unlevered FCF at the equity hurdle with ~2.8x leverage UNDERSTATES equity risk (generous to LB).
#  A7 reverse DCF and an 'everything perpetual' terminal variant added to show the result is not a runoff artifact.
def runoff_factor(r, g, n):
    q = (1 + g) / (1 + r)
    return q * (1 - q ** n) / (1 - q)

def value(disc=0.10, scen='BASE', streams=None, verbose=False, net_debt=None):
    s = dict(BASE_STREAMS if streams is None else streams)
    p = SCEN[scen]
    s['spd'] = SPD_Q4
    spd_lvl = SPD_2027.get(scen, SPD_2027['BASE'])
    cost, rsu, capex = CASH_COST, RSU_COST, CAPEX
    years = [2026.75] + list(range(2027, 2037))
    pv = 0.0; rows = []
    for i, y in enumerate(years):
        frac = 0.25 if i == 0 else 1.0
        t = 0.125 if i == 0 else (y - 2026.75) + 0.5
        if i > 0:
            ph = 0 if y <= 2031 else 1
            for k in s: s[k] *= 1 + p[k][ph]
            if y == 2027: s['spd'] = spd_lvl                    # Speedway steps to its 2027 net level
            cost *= 1.05; rsu *= 1.03; capex *= 1.02
        ebitda = sum(s.values()) - cost                         # Adj. EBITDA equivalent
        ebit = ebitda - rsu - DDA_TAX
        fcf = (ebitda - rsu - TAX * ebit - capex) * frac       # unlevered, after full corporate-equivalent tax
        pv += fcf / (1 + disc) ** t
        rows.append((y, sum(s.values()) * frac, ebitda * frac, fcf))
        last_t = t
    # terminal: allocate 2036 after-tax cash pro rata to streams, each with its own runoff/perpetuity
    tot = sum(s.values())
    at_total = ebitda - rsu - TAX * ebit - capex
    tv = 0.0
    for k, v in s.items():
        share = v / tot
        kind = p[k][2]
        if kind[0] == 'run':
            tv += at_total * share * runoff_factor(disc, kind[1], kind[2])
        else:
            g = kind[1]
            tv += at_total * share * (1 + g) / (disc - g)
    pv_tv = tv / (1 + disc) ** last_t
    shield = TAX * GROSS_DEBT * INT_RATE / disc * 0.5          # half-credit interest tax shield (debt may be paid down)
    nd = NET_DEBT if net_debt is None else net_debt
    eq = pv + pv_tv + shield - nd
    if verbose:
        for r in rows[:7]:
            print(f"  {r[0]:>7}: revenue ${r[1]:6.1f}M  EBITDA ${r[2]:6.1f}M  unlevered FCF ${r[3]:6.1f}M")
        print(f"  EV ${pv + pv_tv:,.0f}M (terminal {pv_tv/(pv+pv_tv):.0%}), +shield ${shield:.0f}M, -net debt ${nd:.0f}M"
              f" => ${eq/SH_DIL:.2f}/unit")
    return eq / SH_DIL

def pw_value(disc):
    v = {k: value(disc, k) + OPTION[k] for k in SCEN}
    return v, sum(WEIGHT[k] * v[k] for k in v)

def irr(price, scen='BASE'):
    lo, hi = 0.03, 0.30
    for _ in range(80):
        m = (lo + hi) / 2
        if value(m, scen) + OPTION[scen] > price: lo = m
        else: hi = m
    return m

def pw_irr(price):
    lo, hi = 0.03, 0.30
    for _ in range(80):
        m = (lo + hi) / 2
        if pw_value(m)[1] > price: lo = m
        else: hi = m
    return m

def tpl_compare():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    try:
        import tpl_model as T
    except Exception as e:
        print("  (tpl_model import failed:", e, ")"); return
    print("\nHEAD-TO-HEAD: TPL (tpl_model.py, unchanged R3 scenarios/weights) at the same hurdles")
    for d in HURDLES:
        v = {k: T.value(disc=d, **T.SCEN[k]) + T.OPTION[k] for k in T.SCEN}
        pwv = sum(T.WEIGHT[k] * v[k] for k in v)
        print(f"  TPL {d:.0%}: " + "  ".join(f"{k} ${x:,.0f}" for k, x in v.items()) + f"  | prob-wtd ${pwv:,.0f}"
              f"  | price/value {340.19/pwv:.2f}x")

def _with(**kw):
    def f(d, sc):
        g = globals(); old = {k: g[k] for k in kw}; g.update(kw)
        try: return value(d, sc)
        finally: g.update(old)
    return f

if __name__ == "__main__":
    print(f"LB units (diluted) {SH_DIL:.2f}M; price ${PRICE}; equity ${PRICE*SH_DIL:,.0f}M; est. 9/30 net debt ${NET_DEBT:.0f}M;"
          f" EV ${PRICE*SH_DIL+NET_DEBT:,.0f}M")
    print(f"  EV / TTM Adj. EBITDA ($200.6M) {(PRICE*SH_DIL+NET_DEBT)/200.6:.1f}x | / Covenant PF ($232.6M) "
          f"{(PRICE*SH_DIL+NET_DEBT)/232.6:.1f}x | / LQA PF ($265.8M) {(PRICE*SH_DIL+NET_DEBT)/265.8:.1f}x")
    print("\nBASE @10%:"); value(0.10, 'BASE', verbose=True)
    print("\nScenario x hurdle (incl. optionality) and probability-weighted (20/45/25/10):")
    for d in (0.085,) + HURDLES:
        v, pwv = pw_value(d)
        print(f"  {d:.1%}: " + "  ".join(f"{k} ${x:,.1f}" for k, x in v.items()) + f"  | prob-wtd ${pwv:,.1f}"
              f"  | price/value {PRICE/pwv:.2f}x")
    print("\nImplied IRR at price (incl. optionality):")
    for p in (PRICE, 70, 60, 50, 40, 35, 30):
        print(f"  ${p:>6}: BASE {irr(p,'BASE'):.1%}  BULL {irr(p,'BULL'):.1%}  BLUE {irr(p,'BLUE'):.1%}  prob-wtd {pw_irr(p):.1%}")
    print("\nSensitivity @10%, BASE: rows = PW-royalty growth 2027-31; cols = easement growth 2027-31")
    cols = (-0.05, 0.0, 0.03, 0.08, 0.12)
    print("  PW\\EAS " + "  ".join(f"{c:>6.0%}" for c in cols))
    base = SCEN['BASE']
    for g in (0.0, 0.04, 0.08, 0.12, 0.16, 0.20):
        line = []
        for c in cols:
            SCEN['TMP'] = {**base, 'pw': (g, g / 2, base['pw'][2]), 'eas': (c, c / 2, base['eas'][2])}
            line.append(value(0.10, 'TMP'))
        print(f"  {g:>5.0%}  " + "  ".join(f"${x:>5.1f}" for x in line))
    SCEN.pop('TMP', None)
    # ROUND 3: audit sensitivities
    print("
AUDIT A4 tax sensitivity (BASE @10%):", "  ".join(f"{t:.0%}: ${_with(TAX=t)(0.10,'BASE'):.1f}" for t in (0.15, 0.22, 0.26)))
    SCEN['EASRUN'] = {**SCEN['BASE'], 'eas': (0.03, 0.02, ('run', -0.05, 30))}
    print("AUDIT A5 easements as -5%/yr x30y runoff instead of +1.5% perpetuity (BASE @10%): "
          f"${value(0.10,'EASRUN'):.1f} vs ${value(0.10,'BASE'):.1f}")
    SCEN.pop('EASRUN')
    # A7: everything perpetual at its 2032-36 growth (max 3%) - the most generous terminal possible
    for sc in ('BASE', 'BULL'):
        SCEN['PERP'] = {k: (v[0], v[1], ('perp', min(0.03, max(v[1], 0.0)))) for k, v in SCEN[sc].items()}
        SPD_2027['PERP'] = SPD_2027[sc]
        print(f"AUDIT A7 all-perpetual terminal ({sc} growth): @10% ${value(0.10,'PERP')+OPTION[sc]:.1f}  @8.5% ${value(0.085,'PERP')+OPTION[sc]:.1f}")
    SCEN.pop('PERP'); SPD_2027.pop('PERP')
    # Reverse DCF: uniform growth g on PW + easements (2027-36, both phases) that equates BASE value to price @10% and @8.5%
    for d in (0.10, 0.085):
        lo, hi = 0.0, 0.60
        for _ in range(60):
            g = (lo + hi) / 2
            SCEN['REV'] = {**SCEN['BASE'], 'pw': (g, g, ('perp', 0.03)), 'eas': (g, g, ('perp', 0.03))}
            SPD_2027['REV'] = SPD_2027['BASE']
            if value(d, 'REV') + OPTION['BASE'] < PRICE: lo = g
            else: hi = g
        print(f"REVERSE DCF @{d:.1%}: PW + easements must compound {g:.1%}/yr for 10 years, then grow 3% forever, to justify ${PRICE}")
    SCEN.pop('REV', None); SPD_2027.pop('REV', None)
    # Acquisition arithmetic: Sept-26 deal ($261.2M for $26.8M seller EBITDA)
    for d in (0.10, 0.085):
        v = 26.8 * (1 - TAX) / (d - 0.02)
        print(f"ACQ NPV @{d:.1%} (2% growth, after tax): value ${v:.0f}M vs price $261.2M -> NPV ${v-261.2:+.0f}M;"
              f" at the market's ~28x EBITDA it 'creates' ${26.8*28-261.2:.0f}M")
    tpl_compare()
