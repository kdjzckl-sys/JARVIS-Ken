# Every external_course_id used by a native Alt. Ego course, the evidence-layer course seeds and
# the published DB seed SQL must exist in the imported external-courses.json.
import json, re
R = 'C:/Users/lionelke/Downloads/Alt.-Ego-/'
ext = {c['id'] for c in json.load(open(R + 'server/data/external-courses.json', encoding='utf-8'))['courses']}
srcs = {'native-courses.json': open(R + 'server/data/native-courses.json', encoding='utf-8').read(),
        'course-seeds.json': open(R + 'assets/data/higher-self/course-seeds.json', encoding='utf-8').read(),
        'seed_courses_published.sql': open(R + 'server/migrations/seed_courses_published.sql', encoding='utf-8').read()}
bad = 0
for name, txt in srcs.items():
    refs = set(re.findall(r'external_course_id"?\s*[:=,]\s*"?\'?([a-z0-9_]+)', txt))
    missing = sorted(r for r in refs if r not in ext and r not in ('null', 'none'))
    bad += len(missing)
    print(name, 'refs', len(refs), 'missing', missing)
print('catalog size', len(ext))
raise SystemExit(1 if bad else 0)
