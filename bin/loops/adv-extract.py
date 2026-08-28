"""Minimal Form ADV text extractor.

No pypdf/pdfminer on this box. Form ADV PDFs are plain FlateDecode content
streams, so zlib + a text-operator scrape is enough to read Item 1 (legal name,
principal office, telephone). Kept in the scratchpad because it is a one-off;
promote it to bin/ if the funds lanes end up leaning on ADV every week.
"""

import re
import sys
import zlib
import pathlib

LPAREN, RPAREN, BSLASH = "(", ")", chr(92)


def extract(raw: bytes) -> str:
    chunks = []
    for m in re.finditer(b"stream\r?\n", raw):
        start = m.end()
        end = raw.find(b"endstream", start)
        if end == -1:
            continue
        try:
            data = zlib.decompress(raw[start:end])
        except Exception:
            continue
        # PDF string literals sit between unescaped parens; grab them and undo
        # the three escapes that actually appear in these files.
        buf, depth, cur = [], 0, []
        esc = False
        for ch in data.decode("latin-1"):
            if esc:
                cur.append(ch)
                esc = False
                continue
            if ch == BSLASH and depth:
                esc = True
                continue
            if ch == LPAREN:
                depth += 1
                if depth == 1:
                    cur = []
                    continue
            elif ch == RPAREN:
                depth -= 1
                if depth == 0:
                    buf.append("".join(cur))
                    continue
                if depth < 0:
                    depth = 0
                    continue
            if depth:
                cur.append(ch)
        chunks.extend(buf)
    return " ".join(chunks)


def main() -> int:
    src = pathlib.Path(sys.argv[1])
    txt = extract(src.read_bytes())
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None
    if out:
        out.write_text(txt, encoding="utf-8")
    print("extracted chars:", len(txt))

    phone_re = re.compile(r"\(?\d{3}\)?[-.\s]{1,2}\d{3}[-.\s]\d{4}")
    phones = []
    for m in phone_re.finditer(txt):
        ctx = txt[max(0, m.start() - 70): m.end() + 20]
        phones.append((m.group().strip(), " ".join(ctx.split())))

    seen = set()
    print("\n--- PHONE CANDIDATES ---")
    for num, ctx in phones:
        if num in seen:
            continue
        seen.add(num)
        print(f"  {num:<18} ... {ctx[-95:]}")
        if len(seen) >= 12:
            break

    for kw in ("Primary", "Legal Name", "Principal Office"):
        i = txt.find(kw)
        if i != -1:
            print(f"\n[{kw}] {' '.join(txt[max(0,i-90):i+180].split())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
