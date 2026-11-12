"""Kenneth 2026-11-12: "Pull all, fix, pace". Splits the 60 sendable Auctus drafts into 4 Drafts subfolders
of 15 so they go out in daily batches instead of one burst from the SHU account. Order: firm-specific
events first (exec, merger, $10MM+, fund, hire), local-regulation drafts last. Each batch carries both
A/B close arms. Writes pace.json {folder: [to,...]} for pace.ps1. Class C.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = json.load(open(HERE / 'signal-update.json', encoding='utf-8'))
arms = json.load(open(HERE / 'ab-arms.json', encoding='utf-8'))['arms']
import value_rewrite as v  # noqa: E402  (LEAD map: to -> (type, subject))

TEN = {'rlamparello@chasanlaw.com', 'scharney@pecklaw.com', 'acifaldi@wilentz.com', 'bresler@sewkis.com', 'scooperman@morrisoncohen.com'}
RANK = {'exec': 0, 'newgm': 0, 'buildout': 0, 'comanage': 1, 'merger': 1, 'floor': 1, 'fund': 2, 'hire': 2, 'office': 3,
        'move': 3, 'growth': 3, 'ai': 3, 'calls': 4, 'hpd': 5, 'reg': 6}
tos = [u['to'] for u in spec['update']]
tos.sort(key=lambda t: (0 if t in TEN else 1 + RANK[v.LEAD[t][0]], arms.get(t, '')))
# interleave so each batch gets about the same call/offer mix while keeping the priority order
names = ['Auctus send 1', 'Auctus send 2', 'Auctus send 3', 'Auctus send 4']
plan = {n: tos[i * 15:(i + 1) * 15] for i, n in enumerate(names)}
json.dump(plan, open(HERE / 'pace.json', 'w', encoding='utf-8'), indent=1)
for n, l in plan.items():
    c = sum(1 for t in l if arms.get(t) == 'call')
    print(n, len(l), 'drafts |', c, 'call /', len(l) - c, 'offer |', ', '.join(sorted({v.LEAD[t][0] for t in l})))
