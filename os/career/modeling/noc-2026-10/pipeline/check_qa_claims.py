"""Check every '$X (+Y%) ... a Hold / a Buy' claim in the Q&A PDF against the price and the +/-10% rating rule."""
import sys, re, pymupdf

sys.stdout.reconfigure(encoding="utf-8")
PDF, P = sys.argv[1], float(sys.argv[2])
t = " ".join(p.get_text() for p in pymupdf.open(PDF)).replace("\n", " ")
rx = re.compile(r"\$([\d,]+\.\d\d) \(([+-][\d.]+)%\)([^.$]{0,70}?)\b(a Hold|a Buy|a SELL|both Holds)")
n, bad = 0, []
for mt in rx.finditer(t):
    v, upct, lab = float(mt.group(1).replace(",", "")), float(mt.group(2)), mt.group(4)
    real = v / P - 1
    r = "BUY" if real >= .10 else ("SELL" if real <= -.10 else "HOLD")
    claim = {"a Hold": "HOLD", "both Holds": "HOLD", "a Buy": "BUY", "a SELL": "SELL"}[lab]
    n += 1
    if abs(real * 100 - upct) > .06 or claim != r:
        bad.append(f"{mt.group(0)}  -> actual {real:+.2%} {r}")
pct = re.compile(r"\$([\d,]+\.\d\d) \(([+-][\d.]+)%\)")
m2 = [(float(a.replace(",", "")), float(b)) for a, b in pct.findall(t)]
off = [(v, u) for v, u in m2 if abs((v / P - 1) * 100 - u) > .06]
print(f"rating claims checked: {n}; inconsistent: {bad or 'none'}")
print(f"'$X (+Y%)' pairs checked: {len(m2)}; upside not matching the price: {off or 'none'}")
for k in ("30-40bp", "weighted value", "Hold, so"):
    print(f"occurrences of {k!r}: {len(re.findall(re.escape(k), t))}")
