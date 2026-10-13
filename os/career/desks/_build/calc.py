"""Worked-example calculator for the desk products guide. All inputs ILLUSTRATIVE.
Pure python (no scipy). Run: py calc.py > calc-out.txt
"""
import math, random

def N(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def n(x): return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)

def bs(S, K, T, r, q, v, call=True):
    d1 = (math.log(S / K) + (r - q + 0.5 * v * v) * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    if call: return S * math.exp(-q * T) * N(d1) - K * math.exp(-r * T) * N(d2)
    return K * math.exp(-r * T) * N(-d2) - S * math.exp(-q * T) * N(-d1)

def bs_greeks(S, K, T, r, q, v):
    d1 = (math.log(S / K) + (r - q + 0.5 * v * v) * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    delta = math.exp(-q * T) * N(d1)
    gamma = math.exp(-q * T) * n(d1) / (S * v * math.sqrt(T))
    vega = S * math.exp(-q * T) * n(d1) * math.sqrt(T) / 100
    theta = (-S * math.exp(-q * T) * n(d1) * v / (2 * math.sqrt(T)) - r * K * math.exp(-r * T) * N(d2) + q * S * math.exp(-q * T) * N(d1)) / 365
    return delta, gamma, vega, theta, d1, d2

print("=== PRIMER: BS call S=100 K=100 T=1 r=4% q=0 vol=20% ===")
c = bs(100, 100, 1, .04, 0, .2); p = bs(100, 100, 1, .04, 0, .2, False)
print("call", round(c, 4), "put", round(p, 4), "parity check C-P", round(c - p, 4), "S-Ke^-rT", round(100 - 100 * math.exp(-.04), 4))
print("greeks delta gamma vega(per volpt) theta(per day) d1 d2", [round(x, 5) for x in bs_greeks(100, 100, 1, .04, 0, .2)])

# ---------------- Rates: flat-ish curve, swap DV01 ----------------
print("\n=== RATES: bootstrap from par OIS rates (annual fixed, ACT/360 approx tau=1) ===")
par = {1: .0400, 2: .0380, 3: .0370, 4: .0368, 5: .0370}
DF = {}
ann = 0
for t in sorted(par):
    s = par[t]
    DF[t] = (1 - s * ann) / (1 + s)
    ann += DF[t]
    print(t, "par", s, "DF", round(DF[t], 6), "zero(cc)", round(-math.log(DF[t]) / t, 6), "annuity", round(ann, 6))
fwd = {t: (DF[t - 1] / DF[t] - 1) if t > 1 else (1 / DF[1] - 1) for t in DF}
print("1y fwd rates", {t: round(f, 6) for t, f in fwd.items()})
A5 = sum(DF.values())
print("5y annuity", round(A5, 6), "par check", round((1 - DF[5]) / A5, 6))
Nn = 100e6
print("DV01 5y swap $100mm approx N*A*1bp", round(Nn * A5 * 1e-4, 0))
# value an off-market swap: receive 4.00% fixed 5y on 100mm
K = .04
pv_recv = Nn * (K * A5 - (1 - DF[5]))
print("PV receive-fixed 4.00% 5y vs par 3.70%:", round(pv_recv, 0), "approx (K-par)*A*N", round((K - .037) * A5 * Nn, 0))

print("\n=== RATES: 10y swap DV01 at flat 4% annual ===")
A10 = sum(1 / 1.04 ** t for t in range(1, 11))
print("annuity10", round(A10, 5), "DV01 $100mm", round(1e8 * A10 * 1e-4))
A2 = sum(1 / 1.04 ** t for t in range(1, 3))
print("annuity2", round(A2, 5), "DV01 $100mm", round(1e8 * A2 * 1e-4))
print("2s10s DV01-neutral: for $100mm 10y need 2y notional", round(1e8 * A10 / A2 / 1e6, 2), "mm")

print("\n=== RATES: Treasury price / duration / DV01 ===")
def bond_price(c, y, T, f=2, face=100):
    nper = int(T * f); cf = c / f * face
    return sum(cf / (1 + y / f) ** k for k in range(1, nper + 1)) + face / (1 + y / f) ** nper
P = bond_price(.04125, .042, 10)
Pu = bond_price(.04125, .0421, 10); Pd = bond_price(.04125, .0419, 10)
dv01 = (Pd - Pu) / 2
mod = dv01 / P * 1e4
conv = (Pu + Pd - 2 * P) / (P * (0.0001) ** 2)
print("10y 4.125% at 4.20%: price", round(P, 4), "DV01 per 100", round(dv01, 5), "per $1mm", round(dv01 * 1e4, 1), "modDur", round(mod, 4), "convexity", round(conv, 2))
print("price at 4.20%-100bp:", round(bond_price(.04125, .032, 10), 4), "dur approx", round(P * (1 + mod * .01 + .5 * conv * .0001), 4))

print("\n=== RATES: Treasury futures basis (ILLUSTRATIVE) ===")
def cf6(c, T):  # conversion factor approx: price at 6% yield / 100, whole semiannual periods
    return bond_price(c, .06, T) / 100
bonds = [("4.000% 2033", .04, 7.0, 0.0), ("4.375% 2034", .04375, 7.75, 0), ("3.875% 2033", .03875, 6.75, 0)]
F = 111.05; repo = .042; days = 60
print("futures", F, "repo", repo, "days", days)
for name, c, T, _ in bonds:
    y = .0415 + (T - 7) * .0004
    cl = bond_price(c, y, T)
    cfac = cf6(c, T)
    gross = cl - F * cfac
    carry = c * 100 * days / 365 - cl * repo * days / 360  # ignore accrued in financing for simplicity
    net = gross - carry
    # implied repo: (F*CF + coupon accrual - clean)/clean * 360/days
    irr = (F * cfac + c * 100 * days / 365 - cl) / cl * 360 / days
    print(name, "yield", round(y, 5), "clean", round(cl, 4), "CF", round(cfac, 4), "gross basis (pts)", round(gross, 4), "32nds", round(gross * 32, 2), "carry", round(carry, 4), "net basis", round(net, 4), "IRR", round(irr, 5))

print("\n=== RATES: Black-76 caplet and Bachelier swaption ===")
def black76(F, K, T, v, call=True):
    d1 = (math.log(F / K) + .5 * v * v * T) / (v * math.sqrt(T)); d2 = d1 - v * math.sqrt(T)
    return F * N(d1) - K * N(d2) if call else K * N(-d2) - F * N(-d1)
Fc, Kc, Tc, vc, tau, dfc = .038, .04, 1.0, .25, .25, math.exp(-.039 * 1.25)
cpl = 1e8 * tau * dfc * black76(Fc, Kc, Tc, vc)
print("caplet $100mm F=3.80 K=4.00 expiry 1y tau .25 vol 25% DF", round(dfc, 5), "price $", round(cpl, 0))
def bach(F, K, T, sn, call=True):
    d = (F - K) / (sn * math.sqrt(T))
    return ((F - K) * N(d) + sn * math.sqrt(T) * n(d)) if call else ((K - F) * N(-d) + sn * math.sqrt(T) * n(d))
# 1y x 10y payer ATM, normal vol 100bp, annuity of 10y fwd swap ~ 8.0 * DF(1)
Aswp = A10 / 1.04  # forward annuity seen today
sw = 1e8 * Aswp * bach(.04, .04, 1, .0100)
print("1y10y ATM payer $100mm normal vol 100bp/yr, fwd annuity", round(Aswp, 4), "price $", round(sw, 0), "= bp running", round(sw / (1e8 * Aswp) * 1e4, 2), "upfront % notional", round(sw / 1e8 * 100, 3))
print("ATM rule of thumb 0.4*sigma*sqrt(T)*A*N:", round(.3989 * .01 * 1 * Aswp * 1e8))

print("\n=== RATES: FRA ===")
Nf, Kf, Lf, tf = 50e6, .040, .043, .25
pay = Nf * (Lf - Kf) * tf / (1 + Lf * tf)
print("FRA 3x6 $50mm K=4.00 settle L=4.30: payment at start", round(pay, 2), "undiscounted", round(Nf * (Lf - Kf) * tf, 2))

print("\n=== SOFR futures ===")
print("SR3 price 96.15 -> rate 3.85%; +1bp move = $25/contract; hedge $100mm 3m exposure: 100e6*0.25*1e-4=$2500/bp -> 100 contracts")

# ---------------- Convertibles ----------------
print("\n=== CONVERTIBLES ===")
face, cpn, T, CR, S0, vol, r, cs, q = 1000, .01, 5, 20, 40, .35, .04, .03, 0
Pcb = 1000
parity = CR * S0
print("conv price", face / CR, "parity", parity, "premium %", round((Pcb - parity) / parity * 100, 2))
floor = sum(cpn / 2 * face / (1 + (r + cs) / 2) ** k for k in range(1, 11)) + face / (1 + (r + cs) / 2) ** 10
print("bond floor at 7% s.a.", round(floor, 2), "investment premium %", round((Pcb - floor) / floor * 100, 2))

def tf_tree(S0, steps=500, call_price=None, call_trigger=None, noncall=3.0, put_time=None, put_price=None, vol=vol, cs=cs, r=r, q=q, ret_tree=False):
    dt = T / steps; u = math.exp(vol * math.sqrt(dt)); d = 1 / u
    p = (math.exp((r - q) * dt) - d) / (u - d)
    cpn_times = set(round(k * 0.5 / dt) for k in range(1, int(T * 2) + 1))
    # terminal
    V = []; C = []
    for j in range(steps + 1):
        S = S0 * u ** j * d ** (steps - j)
        conv = CR * S
        red = face + face * cpn / 2
        if conv >= red: V.append(conv); C.append(0.0)
        else: V.append(red); C.append(red)
    for i in range(steps - 1, -1, -1):
        Vn = []; Cn = []
        t = i * dt
        for j in range(i + 1):
            S = S0 * u ** j * d ** (i - j)
            cont_C = math.exp(-(r + cs) * dt) * (p * C[j + 1] + (1 - p) * C[j])
            cont_E = math.exp(-r * dt) * (p * (V[j + 1] - C[j + 1]) + (1 - p) * (V[j] - C[j]))
            v = cont_C + cont_E; cc = cont_C
            cp = face * cpn / 2 if i in cpn_times and i > 0 else 0.0
            v += cp; cc += cp
            if put_time is not None and abs(t - put_time) < dt / 2 and v < put_price:
                v = put_price; cc = put_price
            if call_price is not None and t >= noncall and (call_trigger is None or S >= call_trigger):
                if v > max(call_price, CR * S):
                    v = max(call_price, CR * S); cc = 0.0 if CR * S >= call_price else call_price
            conv = CR * S
            if conv > v: v = conv; cc = 0.0
            Vn.append(v); Cn.append(cc)
        V, C = Vn, Cn
    return V[0], C[0]

v0, c0 = tf_tree(S0)
print("TF 500-step, no call/put: value", round(v0, 2), "cash-only part", round(c0, 2))
h = 2.0
vu, _ = tf_tree(S0 + h); vd, _ = tf_tree(S0 - h)
delta = (vu - vd) / (2 * h); gamma = (vu - 2 * v0 + vd) / h ** 2
print("delta shares/bond", round(delta, 3), "delta % of parity", round(delta / CR * 100, 1), "gamma shares per $1", round(gamma, 5))
vv, _ = tf_tree(S0, vol=vol + .01)
print("vega per vol pt", round(vv - v0, 3))
vcs, _ = tf_tree(S0, cs=cs + .0001)
print("CS01 per bond per bp", round(vcs - v0, 4))
vcall, ccall = tf_tree(S0, call_price=1000, call_trigger=1.3 * 50)
print("with soft call (NC3, 130% trigger at par):", round(vcall, 2))
vput, _ = tf_tree(S0, put_time=3.0, put_price=1000)
print("with put at par in yr 3:", round(vput, 2))
for S in [10, 20, 30, 40, 50, 60, 80, 100]:
    vs, cs_ = tf_tree(S, steps=300)
    print("S", S, "parity", CR * S, "CB", round(vs, 1), "premium %", round((vs - CR * S) / (CR * S) * 100, 1))
# small 3-step illustrative tree
print("--- 3-step tree (dt=T/3) node values ---")
steps = 3; dt = T / steps; u = math.exp(vol * math.sqrt(dt)); d = 1 / u; p = (math.exp(r * dt) - d) / (u - d)
print("u", round(u, 4), "d", round(d, 4), "p", round(p, 4))
for i in range(steps + 1):
    print(i, [round(S0 * u ** j * d ** (i - j), 2) for j in range(i + 1)])
# zero-coupon version 3-step for clean walk-through
Vt = []; Ct = []
for j in range(steps + 1):
    S = S0 * u ** j * d ** (steps - j)
    if CR * S >= face: Vt.append(CR * S); Ct.append(0.0)
    else: Vt.append(face); Ct.append(face)
print("t=3 V", [round(x, 2) for x in Vt], "C", Ct)
for i in range(steps - 1, -1, -1):
    Vn = []; Cn = []
    for j in range(i + 1):
        S = S0 * u ** j * d ** (i - j)
        cC = math.exp(-(r + cs) * dt) * (p * Ct[j + 1] + (1 - p) * Ct[j])
        cE = math.exp(-r * dt) * (p * (Vt[j + 1] - Ct[j + 1]) + (1 - p) * (Vt[j] - Ct[j]))
        v = cC + cE; cc = cC
        if CR * S > v: v = CR * S; cc = 0
        Vn.append(v); Cn.append(cc)
    Vt, Ct = Vn, Cn
    print("t=", i, "V", [round(x, 2) for x in Vt], "C", [round(x, 2) for x in Ct])

# ---------------- XVA ----------------
print("\n=== XVA: CVA worked example ===")
EE = {1: 2.0e6, 2: 2.8e6, 3: 3.0e6, 4: 2.5e6, 5: 1.4e6}  # $ on $100mm 5y receive-fixed, uncollateralised (ILLUSTRATIVE)
s, R, rr = .015, .40, .039
lam = s / (1 - R)
print("hazard lambda", round(lam, 6))
cva = 0; rows = []
for t in range(1, 6):
    pd_ = math.exp(-lam * (t - 1)) - math.exp(-lam * t)
    dfx = math.exp(-rr * t)
    contrib = (1 - R) * EE[t] * dfx * pd_
    cva += contrib
    rows.append((t, EE[t], round(math.exp(-lam * t), 6), round(pd_, 6), round(dfx, 5), round(contrib, 0)))
for r_ in rows: print(r_)
print("CVA $", round(cva, 0))
Aann = sum(math.exp(-rr * t) for t in range(1, 6))
print("risky-ish annuity", round(Aann, 4), "CVA running bp on $100mm", round(cva / (1e8 * Aann) * 1e4, 2))
# EPE approx & credit triangle check
EPE = sum(EE.values()) / 5
print("EPE (simple avg)", EPE, "credit-triangle approx CVA ~ EPE*spread*annuity", round(EPE * s * Aann, 0))
# CS01 of CVA
lam2 = (s + .0001) / (1 - R)
cva2 = sum((1 - R) * EE[t] * math.exp(-rr * t) * (math.exp(-lam2 * (t - 1)) - math.exp(-lam2 * t)) for t in range(1, 6))
print("CVA CS01 $ per bp", round(cva2 - cva, 0))
# FVA: funding spread 50bp on EE (FCA)
sF = .005
fca = sum(EE[t] * math.exp(-rr * t) * sF * 1 * math.exp(-lam * t) for t in range(1, 6))
print("FCA at 50bp funding spread $", round(fca, 0), "running bp", round(fca / (1e8 * Aann) * 1e4, 2))
# KVA ILLUSTRATIVE: capital profile
K = {1: .8e6, 2: .7e6, 3: .55e6, 4: .35e6, 5: .15e6}
kva = sum(K[t] * .10 * math.exp(-rr * t) for t in range(1, 6))
print("KVA at 10% hurdle $", round(kva, 0), "running bp", round(kva / (1e8 * Aann) * 1e4, 2))

# simulated EE for a 5y swap under normal rates model, to show hump
print("--- MC EE profile 5y receive-fixed par swap $100mm normal vol 100bp (ILLUSTRATIVE) ---")
random.seed(7)
paths = 20000
sig = .01
ee_out = []
pfe = []
for t in [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5]:
    rem = 5 - t
    annr = sum(1 / 1.04 ** k for k in range(1, int(math.ceil(rem)) + 1)) * (rem / math.ceil(rem))
    vals = []
    for _ in range(paths):
        dr = sig * math.sqrt(t) * random.gauss(0, 1)
        vals.append(1e8 * annr * (-dr))  # receive fixed: gain when rates fall
    pos = sorted(max(v, 0) for v in vals)
    ee_out.append((t, round(sum(pos) / paths), round(pos[int(.95 * paths)])))
for e in ee_out: print("t", e[0], "EE", e[1], "PFE95", e[2])

# ---------------- Exotics ----------------
print("\n=== EXOTICS ===")
S, Kx, H, Tx, rx, qx, vx = 100, 100, 80, 1, .04, .02, .20
vanilla = bs(S, Kx, Tx, rx, qx, vx)
lam_ = (rx - qx + .5 * vx * vx) / (vx * vx)
y = math.log(H * H / (S * Kx)) / (vx * math.sqrt(Tx)) + lam_ * vx * math.sqrt(Tx)
cdi = S * math.exp(-qx * Tx) * (H / S) ** (2 * lam_) * N(y) - Kx * math.exp(-rx * Tx) * (H / S) ** (2 * lam_ - 2) * N(y - vx * math.sqrt(Tx))
print("vanilla call", round(vanilla, 4), "down-and-in call (H<=K)", round(cdi, 4), "down-and-out", round(vanilla - cdi, 4))
# down-and-in put H<K (Hull formula)
put_v = bs(S, Kx, Tx, rx, qx, vx, False)
x1 = math.log(S / H) / (vx * math.sqrt(Tx)) + lam_ * vx * math.sqrt(Tx)
y1 = math.log(H / S) / (vx * math.sqrt(Tx)) + lam_ * vx * math.sqrt(Tx)
pdi = (-S * N(-x1) * math.exp(-qx * Tx) + Kx * math.exp(-rx * Tx) * N(-x1 + vx * math.sqrt(Tx))
       + S * math.exp(-qx * Tx) * (H / S) ** (2 * lam_) * (N(y) - N(y1))
       - Kx * math.exp(-rx * Tx) * (H / S) ** (2 * lam_ - 2) * (N(y - vx * math.sqrt(Tx)) - N(y1 - vx * math.sqrt(Tx))))
print("vanilla put", round(put_v, 4), "down-and-in put H=80", round(pdi, 4), "down-and-out put", round(put_v - pdi, 4))
# MC check of DI put with daily monitoring
random.seed(11); M = 20000; steps = 252; dtt = 1 / 252; acc = 0
for _ in range(M):
    s_ = S; hit = False
    for _k in range(steps):
        s_ *= math.exp((rx - qx - .5 * vx * vx) * dtt + vx * math.sqrt(dtt) * random.gauss(0, 1))
        if s_ <= H: hit = True
    if hit: acc += max(Kx - s_, 0)
print("MC daily-monitored DI put", round(math.exp(-rx) * acc / M, 4), "BGK shifted barrier", round(H * math.exp(-.5826 * vx * math.sqrt(dtt)), 4))
# digital
d1 = (math.log(S / Kx) + (rx - qx + .5 * vx * vx) * Tx) / (vx * math.sqrt(Tx)); d2 = d1 - vx * math.sqrt(Tx)
dig = math.exp(-rx * Tx) * N(d2)
print("cash-or-nothing digital call pays 1: ", round(dig, 4))
eps = 1
cs_dig = (bs(S, Kx - eps, Tx, rx, qx, vx) - bs(S, Kx + eps, Tx, rx, qx, vx)) / (2 * eps)
print("call-spread replication 99/101 /2:", round(cs_dig, 4))
# skew adjustment: vol slope -0.2 vol pts per strike point (i.e. -0.002 per $1)
vega_raw = S * math.exp(-qx * Tx) * n(d1) * math.sqrt(Tx)
print("skew-adjusted digital with dsigma/dK=-0.002:", round(dig + vega_raw * .002, 4), "(vega raw", round(vega_raw, 3), ")")
# digital delta near expiry
for tt in [1, .25, 1 / 52, 1 / 252]:
    for SS in [95, 99, 100, 101]:
        dd2 = (math.log(SS / Kx) + (rx - qx - .5 * vx * vx) * tt) / (vx * math.sqrt(tt))
        ddelta = math.exp(-rx * tt) * n(dd2) / (SS * vx * math.sqrt(tt))
        print("digital delta T", round(tt, 4), "S", SS, round(ddelta, 4), end=" | ")
    print()
# Asian: geometric closed form and arithmetic MC (monthly averaging 12 fixings)
print("--- Asian ---")
random.seed(3); M = 40000; fix = 12; dtt = 1 / fix; sa = 0; sg = 0; sa2 = []
for _ in range(M):
    s_ = S; tot = 0; lg = 0
    for k in range(fix):
        s_ *= math.exp((rx - qx - .5 * vx * vx) * dtt + vx * math.sqrt(dtt) * random.gauss(0, 1))
        tot += s_; lg += math.log(s_)
    A_ = tot / fix; G_ = math.exp(lg / fix)
    sa2.append((max(A_ - Kx, 0), max(G_ - Kx, 0)))
disc = math.exp(-rx)
arith = disc * sum(a for a, g in sa2) / M; geo_mc = disc * sum(g for a, g in sa2) / M
# geometric discrete closed form
ts = [(k + 1) / fix for k in range(fix)]
muG = math.log(S) + sum((rx - qx - .5 * vx * vx) * t for t in ts) / fix
varG = vx * vx * sum(min(a, b) for a in ts for b in ts) / fix ** 2
geo_cf = disc * (math.exp(muG + .5 * varG) * N((muG + varG - math.log(Kx)) / math.sqrt(varG)) - Kx * N((muG - math.log(Kx)) / math.sqrt(varG)))
cv = arith - geo_mc + geo_cf
print("Asian arith MC", round(arith, 4), "geo MC", round(geo_mc, 4), "geo closed", round(geo_cf, 4), "control-variate arith", round(cv, 4), "vanilla", round(vanilla, 4), "eff vol geo", round(math.sqrt(varG), 4))
# lookback floating strike call (continuous) Goldman-Sosin-Gatto with q
print("--- Lookback floating-strike call, S=min=100 ---")
Smin = 100
a1 = (math.log(S / Smin) + (rx - qx + .5 * vx * vx) * Tx) / (vx * math.sqrt(Tx)); a2 = a1 - vx * math.sqrt(Tx)
a3 = (math.log(S / Smin) + (-rx + qx + .5 * vx * vx) * Tx) / (vx * math.sqrt(Tx))
Y1 = -2 * (rx - qx - .5 * vx * vx) * math.log(S / Smin) / (vx * vx)
lb = (S * math.exp(-qx * Tx) * N(a1) - S * math.exp(-qx * Tx) * vx * vx / (2 * (rx - qx)) * N(-a1)
      - Smin * math.exp(-rx * Tx) * (N(a2) - vx * vx / (2 * (rx - qx)) * math.exp(Y1) * N(-a3)))
print("floating lookback call", round(lb, 4), "vs ATM vanilla", round(vanilla, 4))
# Quanto forward
print("--- Quanto: foreign index, sigma_S 18%, sigma_X 9%, rho -0.3, rf 2.5%, q 2.5%, rd 4%, T=1 ---")
adj = -(-.3) * .18 * .09
print("quanto drift adjustment -rho*sS*sX =", round(adj, 5), "forward multiplier", round(math.exp((.025 - .025 + adj)), 5))
# variance swap
print("--- Var swap: vega notional 100k, K_vol 20, realised 25 ---")
vn = 100000; Kv = 20; var_n = vn / (2 * Kv)
for real in [15, 18, 20, 22, 25, 35]:
    print("realised", real, "P&L long var", round(var_n * (real ** 2 - Kv ** 2)), "vol-swap approx", vn * (real - Kv))
# Autocallable MC (single underlying, ILLUSTRATIVE)
print("--- Autocallable MC: 3y, annual obs, autocall 100%, coupon 8% p.a. memory-less paid on call, KI 60% at maturity (European), r 4%, q 2%, vol 20% ---")
def autocall(vol_, cpn_=.08, ki=.6, M=40000, seed=5, issuer_spread=0.0):
    random.seed(seed); tot = 0; calls = [0, 0, 0]; ki_hits = 0
    for _ in range(M):
        s_ = 1.0; paid = None
        for yr in range(1, 4):
            s_ *= math.exp((.04 - .02 - .5 * vol_ * vol_) + vol_ * random.gauss(0, 1))
            if yr < 3 and s_ >= 1.0:
                paid = (1 + cpn_ * yr) * math.exp(-(.04 + issuer_spread) * yr); calls[yr - 1] += 1; break
        if paid is None:
            if s_ >= 1.0: paid = (1 + cpn_ * 3); calls[2] += 1
            elif s_ >= ki: paid = 1.0
            else: paid = s_; ki_hits += 1
            paid *= math.exp(-(.04 + issuer_spread) * 3)
        tot += paid
    return tot / M, [c / M for c in calls], ki_hits / M
for vv_ in [.15, .20, .25]:
    val, cl, kh = autocall(vv_)
    print("vol", vv_, "fair value % notional", round(val * 100, 2), "call probs y1,y2,y3", [round(x, 3) for x in cl], "KI loss prob", round(kh, 3))
val8, _, _ = autocall(.20, issuer_spread=.008)
print("vol 20 with 80bp issuer spread discounting:", round(val8 * 100, 2))
for c_ in [.06, .07, .08, .09, .10]:
    v_, _, _ = autocall(.20, cpn_=c_)
    print("coupon", c_, "value", round(v_ * 100, 2))
