"""Fetch an eCode360 filed-law PDF and print its text (pdftotext via stdin, no file).

usage: python _nj_1012_pdf.py <pdf_url> [max_chars] [--keep]
If the PDF has no text layer (scanned), or --keep is passed, the PDF is written to the
system temp dir (outside the repo) so it can be viewed page-by-page; the path is printed.
"""
import sys, subprocess, os, tempfile, re
import requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
PDFTOTEXT = 'C:/Program Files/Git/mingw64/bin/pdftotext.exe'


def main():
    url = sys.argv[1]
    mx = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 6000
    keep = '--keep' in sys.argv
    code = url.split('ecode360.com/')[1].split('/')[0]
    r = requests.get(url, headers=dict(UA, Referer='https://ecode360.com/%s/laws' % code), timeout=90)
    print('HTTP', r.status_code, 'bytes', len(r.content))
    if r.status_code != 200 or r.content[:4] != b'%PDF':
        print(r.content[:200])
        return
    exe = PDFTOTEXT if os.path.exists(PDFTOTEXT) else 'pdftotext'
    p = subprocess.run([exe, '-layout', '-', '-'], input=r.content, capture_output=True)
    t = p.stdout.decode('utf-8', 'replace')
    t = re.sub('[ ]{3,}', '  ', t)
    t = re.sub('(?:' + chr(10) + '[ ]*){3,}', chr(10) + chr(10), t)
    print('text chars', len(t.strip()))
    print(t[:mx])
    if keep or len(t.strip()) < 200:
        d = os.path.join(tempfile.gettempdir(), 'nj1012')
        os.makedirs(d, exist_ok=True)
        fn = os.path.join(d, url.rstrip('/').split('/')[-1].replace('.pdf', '') + '_' + code + '.pdf')
        open(fn, 'wb').write(r.content)
        print('SAVED_FOR_VIEW', fn)
        # scanned: dump the DCT (JPEG) page images so they can be viewed
        b = r.content
        k = 0
        for m in re.finditer(b'/Filter */DCTDecode', b):
            st = b.find(b'stream', m.end())
            if st < 0:
                continue
            st += 6
            while b[st:st + 1] in (b'' + bytes([13]), bytes([10])):
                st += 1
            en = b.find(b'endstream', st)
            k += 1
            jf = fn.replace('.pdf', '_p%02d.jpg' % k)
            open(jf, 'wb').write(b[st:en])
            print('PAGE_IMG', jf)
            if k >= 12:
                break


if __name__ == '__main__':
    main()
