"""Stage promotions of held SMB drafts whose lead turned up a STRONG signal in the held-signal-pass.

Inputs: areas/auctus/upmarket/held-signal-pass/out-*.jsonl (bmw WebSearch pass, one line per firm) and
PLINE below (lead id -> the one plain line that replaces the line after the intro; written by hand
from the cited signal, never by a model pool). Writes promote.json for promote.ps1, plus held179.json
(the held drafts as drafted, for rollback). `--notes` appends SIGNAL PASS lines to deals.json and
draft-promoted rows to lambo/log.csv. Class C, no send.
"""
import csv
import glob
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[3]
NL = chr(10)
sys.path.insert(0, str(R / 'bin' / 'outbound'))
sys.path.insert(0, str(R / 'bin' / 'loops' / 'gates'))
from human_voice import check_voice  # noqa: E402

PLINE = {
    'north-star-title-agency-llc': "I saw North Star brought on Jana Segarra as general manager last fall.",
    'kinderhook-industries-llc': "I saw Kinderhook added Pete & Pete and Boyas as the sixth platform in Fund 8 this summer.",
    'dbd-investment-bank': "I saw DBD opened Salt Lake City and Los Angeles offices last year, which took the firm to four locations.",
    'the-modlin-group': "I saw you partnered with Knight Frank in May to bring them back into New York.",
    'leeds-equity-partners': "I saw Leeds closed Fund VIII at $1.9B in April.",
    'court-square-capital-partners': "I saw Court Square picked up a majority stake in CallTower in April.",
    'stone-goff-partners': "I saw Stone-Goff invested in 5Q Partners in May, alongside 5Q's add-on of One11 Advisors.",
    'stella-point-capital': "I saw Stella Point made its investment in TRX Services back in March.",
    'kislak-company': "I saw Kislak moved into its new Woodbridge headquarters in June.",
}

SENT = re.compile(r'(?<=[.!?])\s+')


def split_intro(p1):
    parts = SENT.split(p1.strip())
    i = next(n for n, s in enumerate(parts) if 'Hoboken' in s)
    if i + 1 < len(parts) and parts[i + 1].startswith('We '):
        i += 1
    return ' '.join(parts[:i + 1]), ' '.join(parts[i + 1:])


def results():
    out = {}
    for f in sorted(glob.glob(str(R / 'areas/auctus/upmarket/held-signal-pass/out-*.jsonl'))):
        for ln in open(f, encoding='utf-8'):
            ln = ln.strip()
            if ln:
                try:
                    o = json.loads(ln)
                    out[o['id']] = o
                except (ValueError, KeyError):
                    pass
    return out


def main():
    L = json.load(open(R / 'areas/auctus/upmarket/smb-drafted-leads.json', encoding='utf-8'))
    held = {o['id']: o for o in L if o['tier'] == 'none'}
    by_to = {o['to'].lower(): o for o in held.values()}
    orig = {}
    for f in sorted(glob.glob(str(R / 'os/auctus/outbound/2026-11-1*/drafts.json'))):
        d = json.load(open(f, encoding='utf-8-sig'))
        items = d if isinstance(d, list) else d.get('drafts', d.get('items', []))
        for x in items:
            t = (x.get('to') or '').lower()
            if t in by_to and t not in orig:
                orig[t] = {'id': by_to[t]['id'], 'firm': by_to[t]['firm'], 'to': t, 'subject': x['subject'], 'body': x['body']}
    json.dump(list(orig.values()), open(HERE / 'held179.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    res = results()
    strong = {i: o for i, o in res.items() if o.get('verdict') == 'STRONG' and i in held}
    print('pass results:', len(res), 'of', len(held), '| STRONG:', len(strong), '| lines written:', len(PLINE))
    for i in strong:
        if i not in PLINE:
            print('  needs line:', i, '|', strong[i].get('date'), '|', strong[i].get('signal', '')[:160])
    prom = []
    for i, line in PLINE.items():
        to = held[i]['to'].lower()
        o = orig[to]
        paras = o['body'].split(NL + NL)
        intro, old = split_intro(paras[1])
        paras[1] = intro + ' ' + line
        body = (NL + NL).join(paras)
        bad = check_voice(o['subject'], body)
        if bad:
            print('VOICE', to, bad)
        prom.append({'to': to, 'subject': o['subject'], 'body': body, 'expect': old})
    json.dump({'promote': prom}, open(HERE / 'promote.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print(len(prom), 'promotions staged')
    if '--notes' in sys.argv:
        from _atomic_json import write_json_atomic
        p = R / 'areas/auctus/lambo/deals.json'
        st = json.load(open(p, encoding='utf-8-sig'))
        TAG = ' · SIGNAL PASS 2026-11-12'
        n = 0
        for d in st['deals']:
            o = res.get(d['id'])
            if d['id'] not in held or not o or TAG in (d.get('notes') or ''):
                continue
            if d['id'] in PLINE:
                d['notes'] = (d.get('notes') or '') + TAG + ' STRONG: ' + o.get('signal', '') + ' (' + o.get('date', '') + ', ' + o.get('url', '') + '); draft rewritten and moved back to Drafts'
            else:
                d['notes'] = (d.get('notes') or '') + TAG + ': web search found no strong dated signal; draft stays held'
            n += 1
        write_json_atomic(str(p), st)
        with open(R / 'areas/auctus/lambo/log.csv', 'a', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            for i in PLINE:
                w.writerow(['2026-11-12', held[i]['firm'], 'draft-promoted', '', 'cruise', '', 'torque',
                            'strong signal found by web search (' + res[i].get('date', '') + '); draft rewritten signal-first and moved back to Drafts'])
        print('notes appended to', n, 'deals;', len(PLINE), 'log rows')


if __name__ == '__main__':
    main()
