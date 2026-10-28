# usage: python -I add_labels.py <labels_jsonl> <spec_json>
# spec_json: {"base": {...shared fields...}, "rows": [{...per-reel fields...}, ...]}; appends base|row per line.
import sys, json
out, spec = sys.argv[1:3]
S = json.load(open(spec, encoding='utf-8'))
with open(out, 'a', encoding='utf-8') as o:
    for r in S['rows']:
        d = dict(S.get('base', {}))
        d.update(r)
        d.setdefault('labeled_by', 'ferrari')
        o.write(json.dumps(d, ensure_ascii=False) + chr(10))
print('appended', len(S['rows']), 'to', out)
