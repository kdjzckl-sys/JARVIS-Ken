"""Extract text from a PDF to a .txt next to scratch dir. Usage: python nj_pdf2txt.py <pdf> <out.txt>"""
import sys
src, out = sys.argv[1], sys.argv[2]
try:
    from pypdf import PdfReader
except ImportError:
    from PyPDF2 import PdfReader
r = PdfReader(src)
with open(out, 'w', encoding='utf-8') as f:
    for i, p in enumerate(r.pages):
        try:
            t = p.extract_text() or ''
        except Exception as e:
            t = f'[page {i} error {e}]'
        f.write(f'\n=== PAGE {i+1} ===\n{t}')
print('pages', len(r.pages))
