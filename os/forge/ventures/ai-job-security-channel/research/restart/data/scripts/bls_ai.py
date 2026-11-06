import sys
sys.stdout.reconfigure(encoding="utf-8")
import openpyxl, collections

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
ws = wb["AI Exposure Categories"]
rows = list(ws.iter_rows(values_only=True))
data = [r for r in rows[2:] if r[0] and r[12] in ("Very high", "High", "Moderate", "Low")]
print("n occupations with category:", len(data))
tot25 = sum(r[2] for r in data)
tot35 = sum(r[3] for r in data)
for cat in ["Very high", "High", "Moderate", "Low"]:
    sub = [r for r in data if r[12] == cat]
    e25 = sum(r[2] for r in sub)
    e35 = sum(r[3] for r in sub)
    wages = sorted(r[8] for r in sub if isinstance(r[8], (int, float)))
    med = wages[len(wages) // 2] if wages else None
    print(f"{cat:10s} occs={len(sub):4d} emp2025={e25:9.1f}k emp2035={e35:9.1f}k "
          f"chg={100*(e35-e25)/e25:5.2f}% share2025={100*e25/tot25:5.1f}% median-occ-wage={med}")
print(f"ALL emp2025={tot25:.1f}k emp2035={tot35:.1f}k chg={100*(tot35-tot25)/tot25:.2f}%")


def show(cat, n):
    print()
    print(f"=== {cat}, by 2025 employment (top {n})")
    sub = sorted([r for r in data if r[12] == cat], key=lambda r: -r[2])
    for r in sub[:n]:
        print(f"{r[0][:62]:62s} {r[1]} emp={r[2]:8.1f}k chg={r[5]:6.1f}% wage={r[8]} edu={r[9]}")


show("Very high", int(sys.argv[2]))
show("High", int(sys.argv[3]))

look = sys.argv[4].split(";") if len(sys.argv) > 4 else []
if look:
    print()
    print("=== lookups")
    for key in look:
        for r in data:
            if key.lower() in r[0].lower():
                print(f"{r[0][:62]:62s} {r[1]} emp={r[2]:8.1f}k chg={r[5]:6.1f}% wage={r[8]} cat={r[12]}")
