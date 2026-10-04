#!/usr/bin/env python3
"""NJ single-member LLC vs S-corp break-even for Auctus (tax year 2026).

Stdlib only, deterministic. Pass T07 (2026-10-04) of the OPC learning layer, hypothesis H8.
Information, not tax advice: every constant below is sourced; the MODEL choices are not
(reasonable-salary rule, receipts margin, extra CPA/payroll cost) and are parameters.

Model (single filer, NJ resident, no other income, standard deduction, no dependents claimed):
  SMLLC : SE tax on 92.35% of P; half of SE tax deducted above the line; QBI = P - half SE;
          federal income tax; NJ GIT on P.
  S-corp: salary W = max(floor, pct*P) (capped at P); both halves of FICA, FUTA, NJ employer
          UI/DI/WF and employee UI/WF/DI/FLI on W; NJ CBT S-corp minimum tax by NJ gross receipts;
          extra payroll+CPA cost; K-1 = P - W - employer taxes - min tax - extra cost;
          QBI = K-1 (salary is NOT QBI); W-2 wage limit applied above the 199A threshold;
          federal income tax; NJ GIT on W + K-1. Optional BAIT: entity pays 5.675% of K-1,
          deducts it federally (Notice 2020-75), member takes the NJ credit (assumed to fully
          offset, i.e. NJ-neutral -- CPA to confirm for an individual member).
Both sides carry the same $75 NJ annual report. Consulting is an SSTB for 199A.

Usage:  python nj_scorp_breakeven.py [--pct 0.40] [--floor 35000] [--extra 1500] [--margin 0.60] [--bait]
"""
import argparse

# ---------------------------------------------------------------- federal, 2026
# SS wage base 2026 = $184,500; SS 6.2%+6.2%, Medicare 1.45%+1.45%; Addl Medicare 0.9% > $200k
#   https://www.irs.gov/taxtopics/tc751
SS_WAGE_BASE = 184_500
SS_RATE_EACH = 0.062
MED_RATE_EACH = 0.0145
ADDL_MED_RATE = 0.009
ADDL_MED_THRESHOLD_SINGLE = 200_000
# SE tax 15.3% (12.4 + 2.9); deduct employer-equivalent half
#   https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes
# 92.35% net-earnings factor: Schedule SE line 4a (statutory, IRC 1402(a)(12)) -- not quoted on a page this pass
SE_FACTOR = 0.9235
# FUTA 6.0% on first $7,000, 5.4% max state credit -> 0.6% net
#   https://www.irs.gov/taxtopics/tc759
FUTA_NET = 0.006
FUTA_BASE = 7_000
# Rev. Proc. 2025-32 (2026 items): standard deduction single $16,100; Table 3 single brackets;
# 199A threshold $201,750 (other returns), phase-in range to $276,750
#   https://www.irs.gov/pub/irs-drop/rp-25-32.pdf
STD_DEDUCTION_SINGLE = 16_100
FED_BRACKETS_SINGLE = [  # (upper bound of bracket, rate)
    (12_400, 0.10), (50_400, 0.12), (105_700, 0.22), (201_775, 0.24),
    (256_225, 0.32), (640_600, 0.35), (float("inf"), 0.37)]
QBI_THRESHOLD_SINGLE = 201_750
QBI_PHASE_IN = 75_000  # 276,750 - 201,750; matches OBBBA's $75k range in 26 USC 199A
QBI_RATE = 0.20
QBI_MIN_DEDUCTION = 400  # P.L. 119-21 minimum, needs >= $1,000 active QBI
#   https://www.law.cornell.edu/uscode/text/26/199A  (199A(c)(4): reasonable comp is not QBI)

# ---------------------------------------------------------------- New Jersey
# NJ GIT single schedule (2020 and after): (upper, rate, subtract)
#   https://www.nj.gov/treasury/taxation/pdf/current/njtaxratesch.pdf
NJ_GIT_SINGLE = [(20_000, 0.014, 0), (35_000, 0.0175, 70.0), (40_000, 0.035, 682.50),
                 (75_000, 0.05525, 1_492.50), (500_000, 0.0637, 2_126.25),
                 (1_000_000, 0.0897, 15_126.25), (float("inf"), 0.1075, 32_926.25)]
# CBT-100S minimum tax by NJ gross receipts (2025 CBT-100S instructions, Line 2b)
#   https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100sins.pdf
NJ_S_MIN_TAX = [(100_000, 375), (250_000, 562), (500_000, 750), (1_000_000, 1_125),
                (float("inf"), 1_500)]
# NJDOL 2026: UI/WF base $44,800; employer new-rate UI 2.6825%, DI 0.5%, WF/SWF 0.1175%;
# worker UI 0.3825%, WF 0.0425% (base 44,800); worker DI 0.19%, FLI 0.23% (base $171,100)
#   https://www.nj.gov/labor/ea/employer-services/rate-info/
NJ_UI_BASE = 44_800
NJ_ER_RATE = 0.026825 + 0.005 + 0.001175
NJ_EE_UIWF_RATE = 0.003825 + 0.000425
NJ_EE_DIFLI_RATE = 0.0019 + 0.0023
NJ_EE_DIFLI_BASE = 171_100
# NJ annual report $75 (LLC and corp alike)  https://www.nj.gov/treasury/revenue/fees.shtml
NJ_ANNUAL_REPORT = 75
# BAIT 5.675% on first $250k of distributive proceeds; SMLLCs ineligible
#   https://www.nj.gov/treasury/taxation/baitpte/
BAIT_RATE_1 = 0.05675


def fed_tax(ti):
    tax, lo = 0.0, 0.0
    for hi, r in FED_BRACKETS_SINGLE:
        if ti > lo:
            tax += (min(ti, hi) - lo) * r
        lo = hi
    return tax


def nj_git(ti):
    for hi, r, sub in NJ_GIT_SINGLE:
        if ti <= hi:
            return max(0.0, ti * r - sub)


def nj_min_tax(receipts):
    for hi, t in NJ_S_MIN_TAX:
        if receipts < hi:
            return t


def qbi_deduction(qbi, w2, ti_before):
    """199A for an SSTB, single filer, no UBIA."""
    if qbi <= 0:
        return 0.0
    excess = max(0.0, ti_before - QBI_THRESHOLD_SINGLE)
    frac = min(1.0, excess / QBI_PHASE_IN)
    app = 1.0 - frac  # SSTB applicable percentage
    tent, wage_lim = QBI_RATE * qbi * app, 0.5 * w2 * app
    if frac == 0:
        ded = tent
    elif frac < 1:
        ded = tent - max(0.0, tent - wage_lim) * frac
    else:
        ded = 0.0
    if qbi >= 1_000:
        ded = max(ded, QBI_MIN_DEDUCTION)
    return min(ded, QBI_RATE * max(0.0, ti_before))


def smllc(P):
    se = SE_FACTOR * P
    ss = 2 * SS_RATE_EACH * min(se, SS_WAGE_BASE)
    med = 2 * MED_RATE_EACH * se + ADDL_MED_RATE * max(0.0, se - ADDL_MED_THRESHOLD_SINGLE)
    half = SS_RATE_EACH * min(se, SS_WAGE_BASE) + MED_RATE_EACH * se
    agi = P - half
    ti0 = max(0.0, agi - STD_DEDUCTION_SINGLE)
    q = qbi_deduction(P - half, 0, ti0)
    fed = fed_tax(ti0 - q)
    nj = nj_git(P)
    return dict(payroll=ss + med, fed=fed, qbi=q, nj=nj, entity=0.0, comp=NJ_ANNUAL_REPORT,
                total=ss + med + fed + nj + NJ_ANNUAL_REPORT)


def scorp(P, pct, floor, extra, margin, bait):
    W = min(P, max(floor, pct * P))
    ss_each = SS_RATE_EACH * min(W, SS_WAGE_BASE)
    med_each = MED_RATE_EACH * W
    addl = ADDL_MED_RATE * max(0.0, W - ADDL_MED_THRESHOLD_SINGLE)
    futa = FUTA_NET * min(W, FUTA_BASE)
    nj_er = NJ_ER_RATE * min(W, NJ_UI_BASE)
    nj_ee = NJ_EE_UIWF_RATE * min(W, NJ_UI_BASE) + NJ_EE_DIFLI_RATE * min(W, NJ_EE_DIFLI_BASE)
    mint = nj_min_tax(P / margin)
    k1 = P - W - ss_each - med_each - futa - nj_er - mint - extra
    bait_paid = BAIT_RATE_1 * max(0.0, k1) if bait else 0.0
    k1_fed = k1 - bait_paid
    agi = W + k1_fed
    ti0 = max(0.0, agi - STD_DEDUCTION_SINGLE)
    q = qbi_deduction(k1_fed, W, ti0)
    fed = fed_tax(ti0 - q)
    nj = nj_git(W + k1)  # BAIT paid is offset by the member credit (assumed full)
    payroll = 2 * (ss_each + med_each) + addl + futa + nj_er + nj_ee
    return dict(W=W, payroll=payroll, fed=fed, qbi=q, nj=nj, entity=mint,
                comp=extra + NJ_ANNUAL_REPORT,
                total=payroll + fed + nj + mint + extra + NJ_ANNUAL_REPORT)


def breakeven(pct, floor, extra, margin, bait, lo=20_000, hi=400_000, step=500):
    prev = None
    for P in range(lo, hi + 1, step):
        s = smllc(P)["total"] - scorp(P, pct, floor, extra, margin, bait)["total"]
        if s >= 0 and (prev is None or prev < 0):
            return P  # == lo means the S-corp already wins at the bottom of the grid
        prev = s
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pct", type=float, default=0.40)
    ap.add_argument("--floor", type=float, default=35_000)
    ap.add_argument("--extra", type=float, default=1_500)
    ap.add_argument("--margin", type=float, default=0.60, help="profit/receipts, for NJ min-tax tier")
    ap.add_argument("--bait", action="store_true")
    a = ap.parse_args()

    print(f"Auctus 2026: SMLLC vs S-corp | salary=max(${a.floor:,.0f}, {a.pct:.0%}*P), "
          f"extra payroll+CPA ${a.extra:,.0f}, margin {a.margin:.0%}, BAIT {'on' if a.bait else 'off'}")
    hdr = (f"{'P':>8} {'W':>8} | {'LLC SE':>7} {'LLC fed':>8} {'LLC QBI':>8} {'LLC tot':>8} | "
           f"{'S pay':>7} {'S fed':>8} {'S QBI':>8} {'S min':>5} {'S tot':>8} | {'save':>7}")
    print(hdr)
    print("-" * len(hdr))
    for P in range(40_000, 200_001, 10_000):
        l, s = smllc(P), scorp(P, a.pct, a.floor, a.extra, a.margin, a.bait)
        print(f"{P:>8,} {s['W']:>8,.0f} | {l['payroll']:>7,.0f} {l['fed']:>8,.0f} {l['qbi']:>8,.0f} "
              f"{l['total']:>8,.0f} | {s['payroll']:>7,.0f} {s['fed']:>8,.0f} {s['qbi']:>8,.0f} "
              f"{s['entity']:>5,.0f} {s['total']:>8,.0f} | {l['total'] - s['total']:>7,.0f}")
    be = breakeven(a.pct, a.floor, a.extra, a.margin, a.bait)
    print(f"\nBREAK-EVEN profit (save >= 0, $500 grid): {'none <= $400k' if be is None else f'${be:,}'}")

    print("\nSensitivity: break-even P by salary rule x extra cost (BAIT off / on)")
    print(f"{'salary rule':>22} | " + " | ".join(f"extra ${e:>5,}" for e in (750, 1_500, 3_000)))
    for pct, floor in ((0.30, 35_000), (0.40, 35_000), (0.50, 35_000), (0.60, 35_000),
                       (0.40, 50_000), (0.40, 60_000), (0.40, 75_000), (0.40, 0)):
        cells = []
        for e in (750, 1_500, 3_000):
            b0 = breakeven(pct, floor, e, a.margin, False)
            b1 = breakeven(pct, floor, e, a.margin, True)
            f = lambda b: "none" if b is None else f"{b/1000:.1f}k"
            cells.append(f"{f(b0):>6}/{f(b1):<6}")
        print(f"{f'max({floor/1000:.0f}k,{pct:.0%})':>22} | " + " | ".join(cells))


if __name__ == "__main__":
    main()
