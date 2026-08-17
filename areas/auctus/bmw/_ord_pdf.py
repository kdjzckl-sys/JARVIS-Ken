import requests, re, zlib, sys

UA = {"User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")}
s = requests.Session()
s.headers.update(UA)

PAR = re.compile(rb"\(((?:[^()" + b"\\\\" + rb"]|" + b"\\\\" + rb".)*)\)")
STREAM = re.compile(rb"stream\r?\n(.*?)endstream", re.S)


def txt(url, referer):
    r = s.get(url, timeout=60, headers={"Referer": referer})
    if r.status_code != 200 or r.content[:4] != b"%PDF":
        return "HTTP %s len %d head %r" % (r.status_code, len(r.content), r.content[:60])
    out = []
    for m in STREAM.finditer(r.content):
        try:
            d = zlib.decompress(m.group(1))
        except Exception:
            continue
        for t in PAR.findall(d):
            out.append(t.decode("latin-1"))
    joined = " ".join(out).replace("\\(", "(").replace("\\)", ")")
    return re.sub(r"\s+", " ", joined)


TARGETS = [
    ("Passaic 2512-26", "https://ecode360.com/PA1001/laws/LF2581337.pdf", "https://ecode360.com/PA1001/laws"),
    ("Passaic 2515-26", "https://ecode360.com/PA1001/laws/LF2604087.pdf", "https://ecode360.com/PA1001/laws"),
    ("Leonia 2026-14", "https://ecode360.com/LE0835/laws/LF2659159.pdf", "https://ecode360.com/LE0835/laws"),
    ("Morristown O-9-2026", "https://ecode360.com/MO0747/laws/LF2698003.pdf", "https://ecode360.com/MO0747/laws"),
    ("Union Twp 5917", "https://ecode360.com/UN1023/laws/LF2776128.pdf", "https://ecode360.com/UN1023/laws"),
]

for lab, u, ref in TARGETS:
    print("=" * 20, lab)
    try:
        print(txt(u, ref)[:1700])
    except Exception as e:
        print("ERR", e)
    print()
