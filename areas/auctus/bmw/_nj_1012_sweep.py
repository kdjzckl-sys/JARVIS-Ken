"""2026-10-12 NJ eCode360 /laws sweep (BMW real-estate lane, NJ ordinance channel).

Same logic as _ecode_sweep_0928.py, but:
  - absolute paths everywhere (runs from any cwd)
  - parses the <tr data-*> attributes of the /laws ledger (title, adopted, subject,
    original filename, LF document id) so every hit carries its PDF URL
  - keeps only laws adopted on/after SINCE that match the housing keyword regex
  - HTTP 429: sleep 60s and retry up to 3 times; the HTTP status of the final attempt
    is stored per muni, so a 429 is never recorded as zero rows
  - ~0.7s between requests
  - resumable: rerun to retry anything not status 200
  - progress lives in the output JSON under "_meta" (no separate log file)
"""
import re, json, time, html, os, sys
import requests

BMW = 'C:/Users/lionelke/Downloads/JARVIS/areas/auctus/bmw'
CODES = BMW + '/_gc_nj_codes.json'
OUT = BMW + '/_nj_1012_sweep_out.json'
SINCE = '2026-09-15'
PAUSE = 0.7
WORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 1
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}

KEY = re.compile('certificat|occupanc|property maintenance|housing|rental|inspection|registration|'
                 'landlord|tenant|lead|vacant|short.?term|resale|smoke|dwelling', re.I)
TR = re.compile('<tr[^>]*?data-document-id="(LF[0-9]+)"([^>]*)>', re.S)
ATTR = re.compile('data-([a-z-]+)="([^"]*)"')
TAG = re.compile('<[^>]+>')


def load():
    if os.path.exists(OUT):
        return json.load(open(OUT, encoding='utf-8'))
    return {}


def save(res):
    tmp = OUT + '.tmp'
    json.dump(res, open(tmp, 'w', encoding='utf-8'), indent=0)
    os.replace(tmp, OUT)


def fetch(s, url):
    """Return (status, text, attempts). 429 -> sleep 60s, retry up to 3 times."""
    attempts = 0
    last = None
    for att in range(4):  # 1 try + 3 retries
        attempts += 1
        try:
            r = s.get(url, timeout=40)
        except Exception as e:
            last = ('EXC', str(e)[:200])
            time.sleep(5)
            continue
        if r.status_code == 429:
            last = (429, '')
            if att < 3:
                time.sleep(60)
            continue
        return r.status_code, r.text, attempts
    return last[0], last[1], attempts


def parse(code, text):
    rows = []
    for m in TR.finditer(text):
        lf = m.group(1)
        attrs = dict((k, html.unescape(v)) for k, v in ATTR.findall(m.group(2)))
        rows.append({
            'lf': lf,
            'ord': attrs.get('title', '') or attrs.get('description', ''),
            'adopted': attrs.get('adopted', ''),
            'subject': attrs.get('subject', ''),
            'filename': attrs.get('original-filename', ''),
            'scan_date': attrs.get('scan-date', ''),
            'type': attrs.get('legislation-type', ''),
            'pdf': 'https://ecode360.com/%s/laws/%s.pdf' % (code, lf),
        })
    return rows


def main():
    codes = json.load(open(CODES, encoding='utf-8'))
    res = load()
    meta = res.get('_meta', {})
    meta.update({'since': SINCE, 'started': meta.get('started') or time.strftime('%Y-%m-%d %H:%M:%S'),
                 'total': len(codes)})
    res['_meta'] = meta
    todo = [n for n in codes if res.get(n, {}).get('status') != 200]
    meta['todo_this_run'] = len(todo)
    # resume pass uses WORKERS threads (one session each); each worker keeps the 0.7s pause
    import threading
    from concurrent.futures import ThreadPoolExecutor
    lock = threading.Lock()
    local = threading.local()
    counter = [0]

    def one(n):
        if not hasattr(local, 's'):
            local.s = requests.Session()
            local.s.headers.update(UA)
        c = codes[n]
        st, text, attempts = fetch(local.s, 'https://ecode360.com/%s/laws' % c)
        entry = {'code': c, 'status': st, 'attempts': attempts}
        if st == 200:
            rows = parse(c, text)
            entry['n_rows'] = len(rows)
            entry['n_law_links'] = text.count('class="law"')
            entry['latest_adopted'] = max([r['adopted'] for r in rows] or [''])
            entry['hits'] = [r for r in rows if r['adopted'] >= SINCE
                             and KEY.search(r['subject'] + ' ' + r['filename'])]
            entry['recent_all'] = [{'ord': r['ord'], 'adopted': r['adopted'], 'subject': r['subject'][:120]}
                                   for r in rows if r['adopted'] >= SINCE]
        else:
            entry['err'] = str(text)[:200] if st == 'EXC' else 'HTTP %s' % st
        with lock:
            res[n] = entry
            counter[0] += 1
            meta['done_this_run'] = counter[0]
            meta['updated'] = time.strftime('%Y-%m-%d %H:%M:%S')
            if counter[0] % 10 == 0:
                save(res)
        time.sleep(PAUSE)

    if WORKERS > 1:
        with ThreadPoolExecutor(WORKERS) as ex:
            list(ex.map(one, todo))
        todo = []
    s = requests.Session()
    s.headers.update(UA)
    for i, n in enumerate(todo):
        c = codes[n]
        st, text, attempts = fetch(s, 'https://ecode360.com/%s/laws' % c)
        entry = {'code': c, 'status': st, 'attempts': attempts}
        if st == 200:
            rows = parse(c, text)
            entry['n_rows'] = len(rows)
            entry['n_law_links'] = text.count('class="law"')
            entry['latest_adopted'] = max([r['adopted'] for r in rows] or [''])
            entry['hits'] = [r for r in rows if r['adopted'] >= SINCE
                             and KEY.search(r['subject'] + ' ' + r['filename'])]
            entry['recent_all'] = [{'ord': r['ord'], 'adopted': r['adopted'], 'subject': r['subject'][:120]}
                                   for r in rows if r['adopted'] >= SINCE]
        else:
            entry['err'] = str(text)[:200] if st == 'EXC' else 'HTTP %s' % st
        res[n] = entry
        meta['done_this_run'] = i + 1
        meta['updated'] = time.strftime('%Y-%m-%d %H:%M:%S')
        if i % 10 == 0:
            save(res)
        time.sleep(PAUSE)
    meta['finished'] = time.strftime('%Y-%m-%d %H:%M:%S')
    munis = [k for k in res if not k.startswith('_')]
    meta['completed_200'] = sum(1 for k in munis if res[k].get('status') == 200)
    meta['n_429'] = sum(1 for k in munis if res[k].get('status') == 429)
    meta['n_other_err'] = sum(1 for k in munis if res[k].get('status') not in (200, 429))
    meta['n_hits'] = sum(len(res[k].get('hits', [])) for k in munis)
    save(res)


if __name__ == '__main__':
    main()
