import json

with open('C:/Users/lionelke/Downloads/JARVIS/runtime/fomc_tmp.json', 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

print(f"current_range: {data['current_range']}")
print(f"quote_date: {data['rows'][0]['quote_date']}")
print()
for r in data['rows'][:4]:
    m = r['meeting']
    ph = round(r['this_meeting']['p_hike'] * 100, 1)
    phold = round(r['this_meeting']['p_hold'] * 100, 1)
    pc = round(r['this_meeting']['p_cut'] * 100, 1)
    cum_h = round(r['vs_today']['p_higher'] * 100, 1)
    stale = r.get('stale', False)
    print(f"{m}: hike {ph}% / hold {phold}% / cut {pc}%; cum_higher_vs_{data['current_range']}: {cum_h}%; stale={stale}")

print()
print("options_check rows:")
for o in data['options_check']['rows']:
    gap = round(o['gap_higher'] * 100, 1)
    flag = " [GAP>10pp]" if abs(gap) > 10 else ""
    print(f"  {o['meeting']}: options {round(o['options_p_higher']*100,1)}% higher vs futures {round(o['futures_p_higher']*100,1)}%, gap={gap}pp{flag}")
print(f"options report_date: {data['options_check']['report_date']}")
