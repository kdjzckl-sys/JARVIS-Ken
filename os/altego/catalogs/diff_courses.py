# Compares the importer's external-courses.json against the committed version, field by field.
import json, subprocess
REPO = 'C:/Users/lionelke/Downloads/Alt.-Ego-'
old = json.loads(subprocess.check_output(['git', '-C', REPO, 'show', 'HEAD:server/data/external-courses.json']).decode('utf-8'))
new = json.load(open(REPO + '/server/data/external-courses.json', encoding='utf-8'))
o = {c['id']: c for c in old['courses']}
n = {c['id']: c for c in new['courses']}
print('old', len(o), 'new', len(n), 'missing', sorted(set(o) - set(n)))
diffs = 0
for k, oc in o.items():
    nc = n.get(k)
    if not nc:
        continue
    for f, v in oc.items():
        if nc.get(f) != v:
            diffs += 1
            if diffs <= 15:
                print('DIFF', k, f, repr(v)[:60], '->', repr(nc.get(f))[:60])
print('field diffs on existing courses:', diffs)
