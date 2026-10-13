# Tests candidate replacement URLs for the broken existing courses. Prints status + page title,
# and for JS pages (Forage) whether the embedded data says not-found. Class C.
import re, html, urllib.request, urllib.error, concurrent.futures as cf
C = {
 'saylor_bus101': ['https://learn.saylor.org/course/bus101'],
 'saylor_bus103': ['https://learn.saylor.org/course/bus103'],
 'saylor_psych101': ['https://learn.saylor.org/course/psych101'],
 'saylor_comm003': ['https://learn.saylor.org/course/comm003'],
 'saylor_phil102': ['https://learn.saylor.org/course/phil102'],
 'hp_leadership': ['https://www.life-global.org/course/13-effective-leadership'],
 'hp_communication': ['https://www.life-global.org/courses'],
 'mit_1401': ['https://ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2023/',
              'https://ocw.mit.edu/courses/14-01sc-principles-of-microeconomics-fall-2011/',
              'https://ocw.mit.edu/courses/14-01-principles-of-microeconomics-fall-2018/'],
 'forage_jpmc_swe': ['https://www.theforage.com/simulations/jpmorgan/software-engineering-zbcq'],
 'forage_bcg': ['https://www.theforage.com/simulations/bcg/strategy-consulting-ivy6'],
 'forage_deloitte_cyber': ['https://www.theforage.com/simulations/deloitte-au/cyber-security-hbsk'],
 'forage_gs_excel': ['https://www.theforage.com/simulations/goldman-sachs/excel-skills-c4b4'],
 'ibm_ai': ['https://skillsbuild.org/students/course-catalog/artificial-intelligence'],
}
def get(u):
    req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126 Safari/537.36'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read(600000).decode('utf-8', 'ignore'); return r.status, r.geturl(), b
    except urllib.error.HTTPError as e: return e.code, u, ''
    except Exception as e: return 'ERR', u, ''
jobs = [(k, u) for k, us in C.items() for u in us]
with cf.ThreadPoolExecutor(8) as ex:
    res = list(ex.map(lambda j: get(j[1]), jobs))
for (k, u), (code, final, b) in zip(jobs, res):
    t = re.findall(r'<title[^>]*>(.*?)</title>', b, re.S | re.I)
    t = html.unescape(t[0].strip())[:90] if t else ''
    nf = 'notFound' if '"notFound":true' in b or 'page not found' in b.lower()[:20000] else ''
    extra = ''
    if 'life-global.org/courses' in u:
        extra = ' | ' + ', '.join(sorted(set(re.findall(r'/course/(\d+-[a-z0-9-]+)', b)))[:80])
    print(k, code, nf, '|', t, '|', final if final != u else '', extra[:2500])
