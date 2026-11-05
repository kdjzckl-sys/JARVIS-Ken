"""Bridge the 5-year DCF ($434 / $655 at beta 1.00) to the 11-year weighted value ($590 at beta 0.75), step by step. Same engine as the workbook."""
import sys, json
from datetime import date

SCR = sys.argv[1]
lay = json.load(open(SCR + "/out/pitch_layout.json"))
fx = json.load(open(SCR + "/out/facts.json"))
rf, erp, kd, tm, px0, sh, debt, cash, tg = .0495, .0441, .0605, .21, 550.30, 142.4, 15197, 3744, .025
stub = (date(2026, 12, 31) - date(2026, 11, 3)).days / 365
E = px0 * sh; we = E / (E + debt)
wacc = lambda b: we * (rf + b * erp) + (1 - we) * kd * (1 - tm)


def flows(sc):
    rev, out = 41954, []
    for i in range(11):
        r = rev * (1 + sc["g"][i]); ebit = r * sc["m"][i]
        u = ebit * (1 - sc["t"][i]) + r * lay["DA"][i] - r * sc["cx"][i] - r * .0028 - (r - rev) * .05
        out.append((u, ebit + r * lay["DA"][i])); rev = r
    return out


def pv5(fl, w):
    return sum(u * (stub if i == 0 else 1) / (1 + w) ** (stub / 2 if i == 0 else stub + i - .5) for i, (u, _) in enumerate(fl[:5]))


def to_share(pv_cf, tv30, w):
    return (pv_cf + tv30 / (1 + w) ** (stub + 4) - debt + cash) / sh


def tv30_from_11yr(fl, w):
    """Value at end-FY30 of the FY31-36 cash flows plus the FY36 terminal value, discounted the way the 11-year model does."""
    v = sum(fl[i][0] / (1 + w) ** (i - 4.5) for i in range(5, 11))
    tv36 = fl[10][0] * (1 + tg) / (w - tg)
    return v + tv36 / (1 + w) ** 6


base = flows(lay["scen"]["Base"])
u30, e30 = base[4]
w1, w75 = wacc(1.0), wacc(.75)
impl = lambda tv, w: (tv / e30, (tv * w - u30) / (tv + u30))

print("Step 1  5-yr DCF as built (beta 1.00, WACC {:.2%}):".format(w1))
for lab, tv in (("perpetuity 2.5%", u30 * 1.025 / (w1 - .025)), ("exit 14.5x", e30 * 14.5)):
    print(f"        {lab:16s} ${to_share(pv5(base, w1), tv, w1):7.2f}")
print("Step 2  same model, WACC {:.2%} (beta 0.75):".format(w75))
for lab, tv in (("perpetuity 2.5%", u30 * 1.025 / (w75 - .025)), ("exit 14.5x", e30 * 14.5)):
    print(f"        {lab:16s} ${to_share(pv5(base, w75), tv, w75):7.2f}")
tvb = tv30_from_11yr(base, w75)
m, g = impl(tvb, w75)
v3 = to_share(pv5(base, w75), tvb, w75)
print(f"Step 3  terminal value = what the 11-yr Base implies for FY31+: TV ${tvb:,.0f}mm = {m:.1f}x FY30 EBITDA = {g:.2%} perpetual growth -> ${v3:.2f}"
      f"   (11-yr Base: ${fx['scen']['Base']['0.75']['vps']:.2f})")
W = fx["weighted"]["0.75"]
tvw = (W * sh + debt - cash - pv5(base, w75)) * (1 + w75) ** (stub + 4)
m2, g2 = impl(tvw, w75)
print(f"Step 4  add the bear (25%) and buy (25%) paths -> weighted ${W:.2f}; on the 5-yr frame that is TV ${tvw:,.0f}mm = {m2:.1f}x FY30 EBITDA = {g2:.2%} perpetual growth")
json.dump({"w1": w1, "w75": w75, "step1_perp": to_share(pv5(base, w1), u30 * 1.025 / (w1 - .025), w1), "step1_exit": to_share(pv5(base, w1), e30 * 14.5, w1),
           "step2_perp": to_share(pv5(base, w75), u30 * 1.025 / (w75 - .025), w75), "step2_exit": to_share(pv5(base, w75), e30 * 14.5, w75),
           "step3": v3, "step3_mult": m, "step3_g": g, "step4": W, "step4_mult": m2, "step4_g": g2}, open(SCR + "/out/bridge.json", "w"), indent=1)
