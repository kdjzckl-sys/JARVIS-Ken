"""Build the reel review page (index.html) from the finished cuts + the July engine queue.
Class C, no model. Run: python -I os/altego/reels/review/build.py
Scores = 2026-10-16 stress test (PRE-POST predictions). Queue verdicts = 2026-10-09 judgment.
"""
import json, os, html, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
R = 'os/altego/reels/'

# path, title, lane/format, grade, score, status, note
FINALS = [
  ('2026-10-14-angle-b-magician/angle-b-magician_1080x1920.mp4', 'Magician: the lever', 'C - identity + product', 'dark', '10.0', 'TEST', 'Top predicted cut. Only angle that leaves "what would I get hired for" open for the read to answer. Slot D1+1.'),
  ('2026-10-08b-which-one/which-one_1080x1920.mp4', 'Which one are you?', 'A - identity quiz', 'light', '7.5', 'TEST', 'Slot D1 (first @altdotego post). 18s runs over the 15s brand bar.'),
  ('2026-10-07-gym-split/out/altego-gym-split_1080x1920.mp4', 'Gym split', 'A - identity quiz', 'dark', '7.5', 'TEST', 'The question is ~8px grey at feed scale. Check that it reads on your phone.'),
  ('2026-10-08-shadow-pairs/shadow-pairs_1080x1920.mp4', 'Shadow pairs', 'A - identity quiz', 'dark', '2.5-7.5', 'TEST', 'Frame 1 never scroll-tested. Judge the first second.'),
  ('2026-10-14-angle-a-sage/angle-a-sage_1080x1920.mp4', 'Sage: ship one', 'C - identity + product', 'light', '5.0', 'TEST', 'Closes its own loop, so less reason to tap through.'),
  ('2026-10-08-creator-unfinished/creator-unfinished_1080x1920.mp4', 'Creator: unfinished', 'C - identity + product', 'dark', '5.0', 'TEST', 'Claim fixed 10-08 ("week-by-week plan").'),
  ('2026-10-14-angle-c-caregiver/angle-c-caregiver_1080x1920.mp4', 'Caregiver: steady hand', 'B - meme card', 'light', '5.0', 'TEST', 'Slot D1+2. "Agree or not?" pulls comments, not taps.'),
  ('2026-10-08-jester-quiet-car/jester-quiet-car_1080x1920.mp4', 'Jester: quiet car', 'B - meme card', 'dark', '5.0', 'TEST', 'Claim fixed 10-08 ("reads the pattern, not the label").'),
  ('2026-10-08-receipts/receipts_1080x1920.mp4', 'Receipts', 'D - D2C', 'light', '5.0', 'HOLD', 'Held in the stress test.'),
  ('2026-10-08b-sage-research/sage-research_1080x1920.mp4', 'Sage: 41 hours researched', 'B - meme card', 'light', '3.75', 'TEST', '16.8s. "41 hours" is an illustrative vignette, not a stat.'),
  ('2026-10-08-sovereign-plan-changes/sovereign-plan-changes_1080x1920.mp4', 'Sovereign: plan changes', 'B - meme card', 'dark', '2.5-5.0', 'TEST', 'Frame 1 never scroll-tested.'),
  ('2026-10-08b-rebel-texts/rebel-texts_1080x1920.mp4', 'Rebel: texts', 'B - meme card', 'light', '3.75', 'RESERVE', '17s.'),
  ('2026-10-08b-explorer-stay/explorer-stay_1080x1920.mp4', 'Explorer: stay', 'B - meme card', 'dark', '3.75', 'RESERVE', '22s, longest of the meme cards.'),
  ('2026-10-08b-sage-and-innocent/sage-and-innocent_1080x1920.mp4', 'Sage and Innocent', 'B - meme card (tag-a-friend)', 'light', '3.75', 'RESERVE', '17s split screen.'),
  ('2026-10-07-launch-interactive/altego-launch-interactive_1080x1920.mp4', 'Launch film (interactive v4)', 'E - product showcase', 'dark', '2.5', 'RESERVE', '39.6s real app capture. Recorded before the sign-in gate was removed and the easiest-first prompt order shipped (10-22), so the flow on screen is out of date.'),
  ('2026-10-05-chasing-greatness/pagani/preview/REAL-athlete_cut_v5-fullbleed_pop_1080x1920_30fps.mp4', 'Chasing Greatness v5', 'brand film', 'editorial', 'n/a', 'HELD', 'Real broadcast athlete footage (MJ / Bolt / tennis). Rights risk: Rights Manager can mute or pull it. Never scored.'),
  ('2026-10-07-launch-brag/altego-launch-brag_1080x1920.mp4', 'Launch brag', 'E - product showcase', 'dark', '0.0', 'DO NOT POST', 'End card shows the URL and says "about 10 minutes". Shown only so you can see why it is out.'),
  ('2026-10-22-founder-broll/broll-start-test_1080x1920.mp4', 'Founder B-roll: starting the test', 'raw B-roll (not a reel)', 'n/a', 'n/a', 'B-ROLL', 'No audio. For your ep24 / ep41 founder reels: trim in CapCut, your voice over it.'),
]

# 2026-10-09 judgment (os/altego/marketing/shortlist/2026-10-09-judgment.md)
QV = {
  'this-is-what-your-identity-reveal': ('REWRITE', '"12 questions" and "Achiever. Individualist" are false.'),
  'the-reveal-no-personality-test-can': ('MERGE', 'Same promise as the reveal reel; merge into it.'),
  'books-don-t-build-you-a': ('REWRITE', 'Closest to usable. "47 saved articles" line is sendable.'),
  'what-would-your-full-potential-look': ('REWRITE', 'Power Hexagon is real; caption register retired.'),
  'three-worlds-one-brain-no-app': ('REWRITE', '"No app does this" is unprovable.'),
  'the-first-thing-alt-ego-does': ('REWRITE', 'Origin Report phases are real.'),
  'this-isn-t-onboarding-it-s': ('DROP', 'Duplicate of "first thing Alt. Ego does", 5s longer.'),
  'your-identity-is-computed-not-guessed': ('REWRITE', '"Behavioral signals" is false: it scores written answers + dilemmas.'),
  'your-identity-isn-t-guessed-it': ('DROP', 'Duplicate; "LLM narrates" false while keyless.'),
  'accountability-from-people-who-won-t': ('HOLD', 'House cards show fabricated "47 active members".'),
  'there-are-people-built-exactly-like': ('HOLD', 'Brotherhood hold.'),
  'your-brotherhood-isn-t-a-group': ('HOLD', 'Brotherhood hold, 30s.'),
  'your-reading-list-has-no-architecture': ('DROP', 'Weaker duplicate of "books".'),
  'three-worlds-one-brain-four-graphs': ('DROP', 'Weaker duplicate of "three worlds".'),
  'your-calendar-doesn-t-know-who-37ce27': ('CHECK', 'Verify what the .ics import actually does first.'),
  'self-knowledge-isn-t-journaling-it': ('CUT', '31s mechanism talk; "LLM explains" false.'),
  'your-calendar-doesn-t-know-who-5d561a': ('CUT', 'Screen time + call history do not exist.'),
  'ai-builds-your-curriculum-from-your': ('CUT', '"AI builds" false while keyless.'),
  'brotherhood-builds-your-inner-circle-by': ('CUT', 'AI matchmaking does not exist.'),
  'most-people-never-find-their-matched': ('CUT', 'Matchmaking claim.'),
  'you-don-t-know-yourself-your': ('REWRITE', 'Best meme hook in the queue; cut to 15s.'),
  'what-you-think-you-are-what': ('REWRITE', '"Astra reads what you actually do" is false.'),
  'the-life-you-re-building-is': ('WEAK', 'A thesis, not a joke.'),
}
CUT_DEFAULT = ('CUT', 'Contrarian / unverified stat / stage model the app does not use.')

def esc(s): return html.escape(str(s), quote=True)

def dur(p):
    try:
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True, timeout=20).stdout.strip()
        return f'{float(out):.1f}s'
    except Exception:
        return '?'

cards = []
for i, (rel, title, lane, grade, score, status, note) in enumerate(FINALS, 1):
    p = REPO / R / rel
    if not p.exists():
        continue
    cards.append(dict(id=f'f{i:02d}', src='/' + R + rel, title=title, lane=lane, grade=grade, score=score, status=status, note=note, secs=dur(p), poster=None))

queue = []
qdir = REPO / 'areas/reels/queue'
for d in sorted(qdir.glob('altego-*')):
    mp4 = d / 'reel.mp4'
    if not mp4.exists():
        continue
    spec = {}
    try: spec = json.loads((d / 'spec.json').read_text(encoding='utf-8'))
    except Exception: pass
    slug = d.name[len('altego-'):]
    hits = sorted((k for k in QV if slug.startswith(k)), key=len, reverse=True)
    v = QV[hits[0]] if hits else CUT_DEFAULT
    hook = spec.get('hook', '')
    if isinstance(hook, dict): hook = hook.get('text') or ' '.join(str(x) for x in hook.values())
    queue.append(dict(id='q-' + slug, src=f'/areas/reels/queue/{d.name}/reel.mp4', poster=f'/areas/reels/queue/{d.name}/cover.jpg' if (d / 'cover.jpg').exists() else None,
                      title=str(hook) or slug, lane='July engine draft', grade='', score='', status=v[0], note=v[1], secs=dur(mp4)))

data = json.dumps({'finals': cards, 'queue': queue}, ensure_ascii=False)
tpl = (HERE / 'template.html').read_text(encoding='utf-8')
(HERE / 'index.html').write_text(tpl.replace('/*__DATA__*/null', data), encoding='utf-8')
print(f'index.html: {len(cards)} finished cuts, {len(queue)} queue drafts')
