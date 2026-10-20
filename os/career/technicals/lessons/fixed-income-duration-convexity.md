# Lesson: duration, DV01, convexity (finance-fundamentals / fixed-income)

Taught by OUTCRY 2026-10-20. Written here because areas/learning/playground is outside career's walls. Owner: copy to areas/learning/playground/lessons/finance-fundamentals/fixed-income.md.

## 1. Why price falls when yield rises
A bond is a fixed set of cash flows. Price = those cash flows discounted at the yield. The coupons never change, so a higher discount rate makes the same cash flows worth less today. That's arithmetic. Macro (QE, inflation, the Fed) explains why yields move, not why price moves the other way.

## 2. Duration: how much price moves
Modified duration D: % change in price ≈ −D × change in yield (in decimal).
- D = 7, yield +1.00% → price ≈ −7%.
- Longer maturity → bigger D, because more of the value sits in far-off cash flows that get discounted many times.
- Higher coupon → smaller D, because more value comes back early.

## 3. DV01: the same thing in dollars per basis point
DV01 = D × market value × 0.0001.
- $1mm position, D = 7 → DV01 = 7 × 1,000,000 × 0.0001 = **$700 per bp**.
- A 100bp move → about $70,000.
- Desks think in DV01 because it makes a 2y and a 30y comparable: a $10mm 2y position (D ≈ 1.9) carries about the same rate risk as a $1mm 30y one (D ≈ 17). Notional hides that; DV01 shows it.

## 4. Convexity: why the estimate is off on big moves
Duration is a straight tangent line drawn on a curve. The real price/yield curve bends above that line (positive convexity) for a plain bond. So:
- Yields UP: the true loss is SMALLER than −D × Δy.
- Yields DOWN: the true gain is BIGGER than D × Δy.
Better estimate: %ΔP ≈ −D·Δy + ½·C·(Δy)².
- D = 7, C = 60, Δy = +1%: −7% + ½·60·(0.01)² = −7% + 0.3% = **−6.7%**.
- Same bond, Δy = −1%: +7% + 0.3% = **+7.3%**.
Convexity always helps the holder of a plain bond. Mortgage bonds are the exception (negative convexity: homeowners refinance when rates fall, capping the rally).

## One-line interview version
"Price is the PV of fixed cash flows, so it moves inversely to yield. Duration is the slope: about D% per 1% in yield; DV01 is that in dollars per bp. Convexity is the curve bending away from the slope, so duration overstates losses and understates gains."
