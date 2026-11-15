import json
o = json.load(open('roster.json'))
w = [x for x in o if (x['hnw'] + x['ind']) >= 100 and not x['dup']]
with open('crds.txt', 'w') as fh:
    for x in w:
        fh.write(x['crd'] + chr(10))
print(len(w))
