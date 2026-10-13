# Builds courses.csv: the source data for the Alt. Ego "Courses" Google Sheet.
#   1. Every course already in the app (Alt.-Ego-/server/data/external-courses.json), unchanged.
#   2. + bugatti's researched rows (courses-research.csv), de-duplicated by id and by URL.
#   3. Every NEW url is fetched live; anything that is not a 2xx/3xx is dropped and listed.
# Class C: no model. Network = plain GETs to the course pages. Run: python build_courses.py [--no-check]
import csv, json, os, sys, urllib.request, urllib.error, concurrent.futures as cf, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
EXISTING = 'C:/Users/lionelke/Downloads/Alt.-Ego-/server/data/external-courses.json'
RESEARCH = os.path.join(HERE, 'courses-research.csv')
OUT = os.path.join(HERE, 'courses.csv')
COLS = ['id', 'external_id', 'platform', 'platform_name', 'title', 'url', 'description', 'estimated_hours', 'credential_type',
        'credential_issuer', 'credential_strength', 'cost', 'exam_required', 'prerequisites', 'archetype_fit',
        'chart_section_fit', 'tags', 'category', 'last_verified_at']
PLATFORM_NAMES = {'saylor': 'Saylor Academy', 'openlearn': 'OpenLearn', 'hp_life': 'HP LIFE', 'ibm_skills': 'IBM SkillsBuild',
                  'cisco': 'Cisco Networking Academy', 'hubspot': 'HubSpot Academy', 'great_learning': 'Great Learning Academy',
                  'simplilearn': 'Simplilearn SkillUp', 'fcc': 'freeCodeCamp', 'forage': 'Forage', 'skillshop': 'Google Skillshop',
                  'oracle': 'Oracle University', 'cs50': 'Harvard CS50', 'mit_ocw': 'MIT OpenCourseWare',
                  'mit_oll': 'MIT Open Learning Library', 'mitx': 'MITx', 'coursera': 'Coursera', 'edx': 'edX', 'alison': 'Alison'}
TAG_CATEGORY = [('finance', 'finance & investing'), ('marketing', 'marketing & sales'), ('sales', 'marketing & sales'),
                ('seo', 'marketing & sales'), ('ads', 'marketing & sales'), ('cybersecurity', 'cybersecurity & cloud'),
                ('cloud', 'cybersecurity & cloud'), ('ai', 'data & AI'), ('ml', 'data & AI'), ('data', 'data & AI'),
                ('analytics', 'data & AI'), ('python', 'programming & CS'), ('programming', 'programming & CS'),
                ('cs', 'programming & CS'), ('web_dev', 'programming & CS'), ('javascript', 'programming & CS'),
                ('csharp', 'programming & CS'), ('simulation', 'career skills & job simulations'),
                ('careers', 'career skills & job simulations'), ('psychology', 'psychology & behavior'),
                ('communication', 'communication & public speaking'), ('presence', 'communication & public speaking'),
                ('leadership', 'leadership & management'), ('management', 'leadership & management'),
                ('learning_skills', 'learning how to learn'), ('math', 'math & statistics'), ('design', 'design & creative'),
                ('business', 'business & entrepreneurship'), ('economics', 'business & entrepreneurship'),
                ('identity', 'psychology & behavior'), ('thinking', 'philosophy & ethics'), ('tech', 'programming & CS')]

def lst(v):
    return '|'.join(v) if isinstance(v, list) else (v or '')

def guess_category(tags):
    for t, c in TAG_CATEGORY:
        if t in tags:
            return c
    return 'general'

def check(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Alt. Ego catalog link check)'})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return 'ERR ' + type(e).__name__

# Link audit of the existing 54 (2026-10-13: bugatti fetched every page; check_existing.py /
# check_titles.py / probe_fixes.py re-checked status AND page title). A row is either fixed to a
# confirmed page or dropped. Never guessed.
FIX_URL = {
    'saylor_bus101': 'https://learn.saylor.org/course/bus101',          # was the Saylor home page
    'saylor_bus103': 'https://learn.saylor.org/course/bus103',
    'saylor_psych101': 'https://learn.saylor.org/course/psych101',
    'saylor_phil102': 'https://learn.saylor.org/course/phil102',
    'hp_leadership': 'https://www.life-global.org/course/13-effective-leadership',  # old id 500s
    'mit_1401': 'https://ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2023/',
    'forage_bcg': 'https://www.theforage.com/simulations/bcg/intro-strategy-consulting-ubsq',
    'cisco_net': 'https://www.netacad.com/courses/networking-basics',
    'cisco_intro_cyber': 'https://www.netacad.com/courses/introduction-to-cybersecurity',
    'cisco_python1': 'https://www.netacad.com/courses/python-essentials-1',
    'mitx_supply': 'https://learn.mit.edu/courses/course-v1:MITxT+CTL.SC0x',
}
DROP = {  # id -> why (dead, or the URL now serves a different course)
    'saylor_comm003': '404', 'hp_communication': 'id 19 now serves Growth Engine',
    'hp_cashflow': 'id 22 now serves Finding Funding', 'hp_marketing': 'id 26 now serves Unique Value Proposition',
    'ol_assertive': 'dead', 'ol_resilience': 'dead', 'ol_managing_pressure': 'dead',
    'ibm_ai': 'redirects to high-school educators page', 'ibm_cyber': 'same', 'ibm_data': 'same',
    'hub_seo': 'redirects to a different (AEO) certification', 'gs_ads_search': 'Not Found',
    'gs_analytics': 'Not Found', 'oracle_cloud_explorer': '404', 'mit_oll_minds': '404', 'mit_oll_data': '404',
    'forage_jpmc_swe': 'simulation gone', 'forage_deloitte_cyber': 'simulation gone', 'forage_gs_excel': 'simulation gone',
    'alison_diploma_psych': 'redirects to catalog', 'simp_pm': 'catalog page, not a course',
    'edx_python_for_ds': 'catalog page, not a course',
}
dropped_existing = []

rows, ids, urls = [], set(), set()
for c in json.load(open(EXISTING, encoding='utf-8'))['courses']:
    if c['id'] in DROP:
        dropped_existing.append((c['id'], DROP[c['id']])); continue
    if c['id'] in FIX_URL:
        c = dict(c, url=FIX_URL[c['id']], last_verified_at='2026-10-13')
    if c['platform'] == 'saylor':      # every Saylor page says "Free Certificate"
        c = dict(c, cost='free')
    r = {k: '' for k in COLS}
    for k in COLS:
        if k in c:
            r[k] = lst(c[k]) if k in ('archetype_fit', 'tags') else ('' if c[k] is None else str(c[k]).lower() if isinstance(c[k], bool) else str(c[k]))
    r['platform_name'] = c.get('platform_name') or PLATFORM_NAMES.get(c['platform'], c['platform'])
    r['category'] = c.get('category') or guess_category(c.get('tags') or [])
    rows.append(r); ids.add(r['id'].lower()); urls.add(r['url'].rstrip('/').lower())
existing_n = len(rows)

new, skipped = [], []
if os.path.exists(RESEARCH):
    for r in csv.DictReader(open(RESEARCH, encoding='utf-8')):
        r = {k: (r.get(k) or '').strip() for k in COLS}
        if not r['id'] or not r['url']:
            skipped.append((r.get('title'), 'missing id/url')); continue
        if r['id'].lower() in ids or r['url'].rstrip('/').lower() in urls:
            skipped.append((r['title'], 'duplicate')); continue
        ids.add(r['id'].lower()); urls.add(r['url'].rstrip('/').lower())
        new.append(r)

dead = []
if new and '--no-check' not in sys.argv:
    with cf.ThreadPoolExecutor(12) as ex:
        codes = list(ex.map(lambda r: check(r['url']), new))
    keep = []
    today = datetime.date.today().isoformat()
    for r, code in zip(new, codes):
        # 403/429 = bot wall on a live page (Coursera, edX do this); keep but do not stamp it verified by us.
        if isinstance(code, int) and (200 <= code < 400):
            r['last_verified_at'] = r['last_verified_at'] or today; keep.append(r)
        elif code in (403, 429):
            keep.append(r)
        else:
            dead.append((r['title'], r['url'], code))
    new = keep

rows += new
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print('existing kept', existing_n, '(dropped', len(dropped_existing), ', fixed', len(FIX_URL), ') + new', len(new), '=', len(rows), '->', OUT)
for d in dropped_existing: print('   dropped existing', d)
if skipped: print('skipped', len(skipped), [s for s in skipped][:10])
if dead:
    print('DROPPED (dead link)', len(dead))
    for d in dead: print('  ', d)
