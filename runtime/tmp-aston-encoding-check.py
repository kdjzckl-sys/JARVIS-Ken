import sys
d = open(sys.argv[1], 'rb').read()
print('bytes', len(d))
print('BOM', d[:3] == bytes([239, 187, 191]))
print('non-ascii bytes:', sorted(set(b for b in d if b > 127)))
t = d.decode('utf-8')
print('em-dash:', t.count(chr(8212)), 'en-dash:', t.count(chr(8211)), 'curly-apos:', t.count(chr(8217)))
print('paragraphs:', len([p for p in t.split('\n\n') if p.strip()]))
print('words:', len(t.split()))
