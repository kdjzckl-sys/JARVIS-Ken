import datetime, os, re, sys
# Finalize the 2026-11-17 re-fire: char count + weekday checks, append fragments, write brief, state, memory; verify.
R = 'C:/Users/lionelke/Downloads/JARVIS'
H = R + '/runtime/pirate/s1117b'
note = ("Jenny: I'm a PM at Hall Street Fund, Seton Hall's student-run fund. You've spoken to Seton Hall students twice on "
        "the advisor path. Would you do 30 min on Zoom with two of our analysts, Tue Feb 9 at 6pm ET? A 15-min call works too; "
        "a no is fine. Kenneth Lionel")
cc = len(note)
assert cc <= 300, cc
days = ['2026-12-14', '2026-12-16', '2026-12-17', '2026-12-30', '2026-12-31', '2027-01-29', '2027-02-09']
wd = ', '.join(datetime.date.fromisoformat(d).strftime('%a') + ' ' + d for d in days)
print('CC', cc)
print('WD', wd)
exp = {'2026-12-14': 'Mon', '2026-12-16': 'Wed', '2026-12-17': 'Thu', '2026-12-30': 'Wed', '2026-12-31': 'Thu', '2027-01-29': 'Fri', '2027-02-09': 'Tue'}
for d, w in exp.items():
    assert datetime.date.fromisoformat(d).strftime('%a') == w, (d, w)
pairs = [('frag-pipeline.md', 'areas/network/alumni/pipeline.md'), ('frag-unverified.md', 'areas/network/alumni/unverified.md'), ('frag-events.md', 'areas/network/alumni/events.md')]
for src, dst in pairs:
    txt = open(H + '/' + src, encoding='utf-8').read().replace('__CC__', str(cc)).replace('__WD__', wd)
    assert '__' not in re.sub(r'`[^`]*`', '', txt).replace('c_education', ''), src
    before = os.path.getsize(R + '/' + dst)
    with open(R + '/' + dst, 'a', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    print(dst, before, '->', os.path.getsize(R + '/' + dst))
now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
bdir = R + '/JARVIS/wiki/raw/agents/pirate'
os.makedirs(bdir, exist_ok=True)
bp = bdir + '/2026-11-17-pirate-alumni-refire.md'
n = 2
while os.path.exists(bp):
    bp = bdir + '/2026-11-17-pirate-alumni-refire-' + str(n) + '.md'
    n += 1
pipe = open(H + '/frag-pipeline.md', encoding='utf-8').read().replace('__CC__', str(cc))
unv = open(H + '/frag-unverified.md', encoding='utf-8').read()
brief = ('---\ntype: agent-brief\nagent: pirate\ndate: 2026-11-17\nslug: pirate-alumni\nmode: source + draft\nsourced: 0\ndrafted: 2\n---\n\n'
         '# Pirate alumni pass, 2026-11-17 re-fire: 0 verified, 2 drafted\n\n'
         'Mode: Source + Draft. **Under-delivered on sourcing: 0 verified net-new.** The blocker: the four untouched advisor-site doors '
         '(Janney, Ameriprise, Northwestern Mutual, Edward Jones) print no class years, and Merrill was mined dry at 09:58. '
         'Seven Seton Hall-tied near-misses went to `areas/network/alumni/unverified.md`. Two drafts (DW Daly, DX McCarthy) are written '
         'for a new Kenneth-hosted Zoom, Tue 2027-02-09. Binding constraint: 0 `sent` statuses in pipeline.md.\n\n'
         'Related: [[Hall Street Fund]] · [[Seton Hall University]] · [[Stillman School of Business]]\n'
         + pipe + '\n' + unv)
open(bp, 'w', encoding='utf-8', newline='\n').write(brief)
print('brief', bp, os.path.getsize(bp))
state = ('- ' + now + ' | sourced 0 / drafted 2 (DW Daly LinkedIn ' + str(cc) + '/300 Wed 12-16, warm signal, non-alum; DX McCarthy email Thu 12-17; '
         'both Advisor Zoom 3 Tue 2027-02-09, Kenneth-hosted, gated on 2 analysts by Mon 12-14); door = Janney sitemap 1,395 pages / 2 err / 5 SHU hits / 0 class years '
         '+ Ameriprise (403) + NW Mutual + Edward Jones, 7 to unverified; UNDER-DELIVERED on sourcing: advisor doors print no class years | slug: pirate-alumni\n'
         '<!-- draft-count: 2 -->\n')
with open(R + '/areas/network/pirate/state.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(state)
mem = ('- 2026-11-17: Janney advisor sites (advisor.janney.com) publish a full sitemap.xml (5,110 URLs; robots allows team pages). Bios are prose with NO '
       'education years: 1,395 team/root pages -> 5 Seton Hall hits -> 0 verified. Ameriprise profiles 403 to fetch; NW Mutual + Edward Jones search yields 0-1, no years. '
       'Of the advisor-site doors, only Merrill c_education prints a class year. Script runtime/pirate/s1117b/janney.py. Jenny Daly (Janney Hackensack) spoke to SHU students 2x in 2022, alum tie unconfirmed.\n')
with open(R + '/os/career/agents/pirate/MEMORY.md', 'a', encoding='utf-8', newline='\n') as f:
    f.write(mem)
print('state+memory appended at', now)
