# Rewrites every entry of the in-app APPROVED_COURSES list (course composer) from the imported
# catalog (server/data/external-courses.json), so the composer's links match the Courses sheet:
# repaired URLs, retired courses re-pointed, dropped ones removed. Same ids, same line shape.
import json, re
BS = chr(92)
R = 'C:/Users/lionelke/Downloads/Alt.-Ego-/'
p = R + 'alt-ego-app.html'
s = open(p, encoding='utf-8').read()
cat = {c['id']: c for c in json.load(open(R + 'server/data/external-courses.json', encoding='utf-8'))['courses']}
APP_ONLY_ALIAS = {'forage_gs_ib': 'forage_gs_excel'}   # app-only id for the same dead Goldman simulation

start = s.index('const APPROVED_COURSES = [')
end = s.index('];', start)
block = s[start:end]
sources = set(re.findall(r"\{ id:'([a-z0-9_]+)',\s+name:", s[s.index('const APPROVED_SOURCES = ['):start]))

def js(v):
    return "'" + str(v).replace(BS, BS + BS).replace("'", BS + "'") + "'"

out, changed, removed = [], [], []
for line in block.split('\n'):
    m = re.match(r"(\s*)\{ id:'([a-z0-9_]+)'", line)
    if not m:
        out.append(line); continue
    ind, cid = m.group(1), m.group(2)
    c = cat.get(cid) or cat.get(APP_ONLY_ALIAS.get(cid, ''))
    if not c:
        removed.append(cid); continue
    plat = c['platform'] if c['platform'] in sources else None
    if not plat:
        removed.append(cid + ' (platform ' + c['platform'] + ' not approved)'); continue
    hours = c.get('estimated_hours') or 10
    tags = c.get('tags') or []
    new = (ind + "{ id:" + js(cid) + ", platformId:" + js(plat) + ", title:" + js(c['title']) + ", url:" + js(c['url'])
           + ", tags:[" + ",".join(js(t) for t in tags) + "], hours:" + str(int(hours) if float(hours).is_integer() else hours) + " },")
    if new.strip() != line.strip():
        changed.append(cid)
    out.append(new)
s = s[:start] + '\n'.join(out) + s[end:]
open(p, 'w', encoding='utf-8', newline='').write(s)
print('rewritten', len(changed), '| removed', removed)
