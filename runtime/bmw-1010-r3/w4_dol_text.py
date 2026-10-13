import sys, glob, os, re
D = 'C:/Users/lionelke/Downloads/JARVIS/runtime/bmw-1010-r3/raw/w4/dol'
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader
for f in sorted(glob.glob(os.path.join(D, '*.pdf'))):
    if os.path.getsize(f) < 10000:
        continue
    r = PdfReader(f)
    txt = '\n'.join((p.extract_text() or '') for p in r.pages)
    open(f[:-4] + '.txt', 'w', encoding='utf-8').write(txt)
    # print paragraphs that look like business news
    paras = re.split(r'\n(?=[A-Z][^\n]{0,80}\()|\n\s*\n', txt)
    print('=====', os.path.basename(f))
    for line in re.split(r'(?<=[.])\s*\n', txt):
        l = ' '.join(line.split())
        if re.search(r'\b(IDA|Industrial Development|expan|acquir|jobs|employees|headquarter|relocat)', l) and len(l) > 60:
            print('-', l[:420])
