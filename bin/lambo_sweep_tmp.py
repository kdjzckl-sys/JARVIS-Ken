import json
import sys
from datetime import datetime, timezone
from collections import Counter

with open('areas/auctus/lambo/deals.json', 'r', encoding='utf-8') as f:
    raw = json.load(f)
deals = raw['deals'] if isinstance(raw, dict) and 'deals' in raw else raw

today = datetime.now(timezone.utc).date()

stage_counts = Counter(d.get('stage', 'unknown') for d in deals)
print('STAGE COUNTS:')
for s, c in sorted(stage_counts.items()):
    print(f'  {s}: {c}')

STAGE_VAL = {
    'proposal': 6,
    'negotiation': 7,
    'qualified': 5,
    'contacted': 3,
    'sourced': 1,
    'closed won': 2,
    'won': 2,
    'lost': 0,
    'closed lost': 0,
}

print('\nOVERDUE NEXT_TOUCH (top 20 by stage_val x days_overdue):')
overdue = []
for d in deals:
    nt = d.get('next_touch') or d.get('next_touch_date') or ''
    if not nt or len(nt) < 10:
        continue
    try:
        nt_date = datetime.strptime(nt[:10], '%Y-%m-%d').date()
        days_over = (today - nt_date).days
        if days_over <= 0:
            continue
        stage = (d.get('stage') or '').lower()
        sv = STAGE_VAL.get(stage, 2)
        notes_raw = d.get('notes') or ''
        notes_tail = notes_raw[-300:] if len(notes_raw) > 300 else notes_raw
        channels = d.get('channels') or {}
        phone = channels.get('phone', '') if isinstance(channels, dict) else ''
        overdue.append({
            'company': d.get('title', '?'),
            'name': d.get('subtitle', ''),
            'stage': stage,
            'sv': sv,
            'days_over': days_over,
            'next_touch': nt[:10],
            'score': sv * days_over,
            'notes_tail': notes_tail,
            'phone': phone,
            'updated': d.get('updated') or '',
        })
    except Exception as e:
        pass

overdue.sort(key=lambda x: -x['score'])
for o in overdue[:20]:
    print(f"  [{o['stage']}] {o['company']} / {o['name']} | {o['days_over']}d overdue | next_touch={o['next_touch']} | phone={o['phone']}")
    if o['notes_tail']:
        tail = o['notes_tail'].replace('\n', ' ')[:200]
        print(f"    notes_tail: {tail}")

print(f'\nTotal overdue with next_touch set: {len(overdue)}')

# Stale deals: no activity since threshold by stage
STALE_DAYS = {
    'proposal': 7,
    'contacted': 10,
    'qualified': 10,
    'sourced': 999,  # sourced backlog, skip
}

print('\nSTALE DEALS (no activity beyond stage threshold):')
stale = []
for d in deals:
    stage = (d.get('stage') or '').lower()
    threshold = STALE_DAYS.get(stage)
    if threshold is None or threshold == 999:
        continue
    last = d.get('updated') or ''
    if not last or len(last) < 10:
        continue
    try:
        last_date = datetime.strptime(last[:10], '%Y-%m-%d').date()
        days_stale = (today - last_date).days
        if days_stale > threshold:
            notes_raw = d.get('notes') or ''
            notes_tail = notes_raw[-200:] if len(notes_raw) > 200 else notes_raw
            channels = d.get('channels') or {}
            phone = channels.get('phone', '') if isinstance(channels, dict) else ''
            stale.append({
                'company': d.get('title', '?'),
                'stage': stage,
                'days_stale': days_stale,
                'threshold': threshold,
                'phone': phone,
                'notes_tail': notes_tail,
            })
    except Exception:
        pass

stale.sort(key=lambda x: (-STAGE_VAL.get(x['stage'], 0), -x['days_stale']))
for s in stale[:15]:
    print(f"  [{s['stage']}] {s['company']} | {s['days_stale']}d stale (threshold {s['threshold']}d) | phone={s['phone']}")

print(f'\nTotal stale: {len(stale)}')

# Signal changes: deals updated since last run (last 7 days) with notable notes
print('\nSIGNAL CHANGES (updated in last 14d with note content):')
cutoff = datetime.strptime('2026-10-22', '%Y-%m-%d').date()
signals = []
for d in deals:
    upd = d.get('updated') or ''
    if not upd or len(upd) < 10:
        continue
    try:
        upd_date = datetime.strptime(upd[:10], '%Y-%m-%d').date()
        if upd_date < cutoff:
            continue
        stage = (d.get('stage') or '').lower()
        notes_raw = d.get('notes') or ''
        notes_tail = notes_raw[-400:] if len(notes_raw) > 400 else notes_raw
        if not notes_tail.strip():
            continue
        channels = d.get('channels') or {}
        phone = channels.get('phone', '') if isinstance(channels, dict) else ''
        signals.append({
            'company': d.get('title', '?'),
            'stage': stage,
            'updated': upd[:10],
            'notes_tail': notes_tail,
            'phone': phone,
        })
    except Exception:
        pass

signals.sort(key=lambda x: x['updated'], reverse=True)
for s in signals[:10]:
    tail = s['notes_tail'].replace('\n', ' ')[:300]
    print(f"  [{s['stage']}] {s['company']} | updated={s['updated']} | phone={s['phone']}")
    print(f"    fragment: {tail}")

print(f'\nTotal signal-change candidates: {len(signals)}')
