"""Encode a portrait set into the app's `assets/archetypes/`.

The shipped assets are NOT copies of the portraits -- they are 800x1200
progressive JPEGs at quality 80. That recipe was undocumented until 2026-08-25
and had to be recovered by re-encoding an untouched portrait at candidate
qualities until the byte count matched the shipped file exactly (warrior:
23104 bytes at q80, byte-for-byte). Encoding at any other setting rewrites all
twelve files and buries a two-file change in a twelve-file diff.

--check re-encodes and reports what WOULD change, without writing.

Usage: ship-art.py [--set portraits-v7] [--check]
"""
import argparse, io, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
APP = os.path.join(os.path.dirname(REPO), "Alt.-Ego-", "assets", "archetypes")
SIZE = (800, 1200)
QUALITY = 80


def encode(path):
    im = Image.open(path).convert("RGB").resize(SIZE, Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=QUALITY, progressive=True, optimize=True)
    return b.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default="portraits-v7")
    ap.add_argument("--app", default=APP)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    src = os.path.join(REPO, "areas", "alt-ego", "archetype-art", a.set)
    if not os.path.isdir(src):
        sys.exit("no such set: " + src)
    changed = total = 0
    for f in sorted(os.listdir(src)):
        if not f.lower().endswith(".jpg"):
            continue
        data = encode(os.path.join(src, f))
        dest = os.path.join(a.app, f)
        old = open(dest, "rb").read() if os.path.exists(dest) else b""
        total += len(data)
        if data != old:
            changed += 1
            print(f"  {'would change' if a.check else 'wrote'}  {f}  "
                  f"{len(old)//1024}KB -> {len(data)//1024}KB")
            if not a.check:
                open(dest, "wb").write(data)
    print(f"{changed} changed, set is {total//1024}KB across {len(os.listdir(src))-1} files")


if __name__ == "__main__":
    main()
