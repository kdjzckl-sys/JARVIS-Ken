import json
NL = chr(10)
R = 'C:/Users/lionelke/Downloads/JARVIS/'
p = json.load(open(R + 'areas/auctus/bmw/_pool_1102.json'))


def pick(reg, k, lo=10, hi=45):
    xs = [c for c in p[reg] if lo <= c['n'] <= hi and c['offices'] <= 3 and c['broker_of_record']]
    return xs[:k]


w1 = pick('LI_BORO', 30)
w2 = pick('NYC_CORE', 18) + pick('HV', 14)
for nm, xs in (('w1', w1), ('w2', w2)):
    path = R + 'runtime/bmw-nightly/re-1102-' + nm + '.txt'
    with open(path, 'w', encoding='utf-8') as f:
        for c in xs:
            f.write(c['name'] + ' | ' + str(c['n']) + ' licensees | ' + c['addr'] + ', ' + c['city'] + ' NY ' + c['zip']
                    + ' | offices ' + str(c['offices']) + ' | broker(s) of record: ' + ', '.join(c['broker_of_record']) + NL)
    print(nm, len(xs))
    print(open(path, encoding='utf-8').read()[:1200])

d = json.load(open(R + 'areas/auctus/bmw/_gc_nj_codes.json'))
print('nj codes', len(d), list(d.items())[:3])
