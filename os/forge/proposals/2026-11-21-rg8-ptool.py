"""Byte-safe patch tool (ANVIL memory 10-09/10-15): keep BOM, keep line endings, exact-match-once,
stage every file before writing any, compare non-ASCII byte counts, temp + replace.

  py -3 -I ptool.py install <src> <dst> [--crlf] [--bom]
  py -3 -I ptool.py apply <spec.json>     # {"files": {path: [[find, repl], ...]}}  (find/repl in LF form)
"""
import json, os, sys, tempfile

BOM = b"\xef\xbb\xbf"


def nonascii(b: bytes) -> int:
    return sum(1 for x in b if x > 127)


def load(path):
    raw = open(path, "rb").read()
    bom = raw.startswith(BOM)
    body = raw[3:] if bom else raw
    crlf = b"\r\n" in body
    bare = body.replace(b"\r\n", b"").count(b"\n")
    if crlf and bare:
        raise SystemExit(f"{path}: mixed line endings ({bare} bare LF), refusing")
    text = body.decode("utf-8").replace("\r\n", "\n")
    return raw, bom, crlf, text


def dump(text, bom, crlf):
    if crlf:
        text = text.replace("\n", "\r\n")
    b = text.encode("utf-8")
    return (BOM + b) if bom else b


def write_atomic(path, data):
    d = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=d, prefix=".ptool-")
    with os.fdopen(fd, "wb") as fh:
        fh.write(data)
    os.replace(tmp, path)


def main(argv):
    if argv[0] == "install":
        src, dst = argv[1], argv[2]
        text = open(src, "rb").read().decode("utf-8").replace("\r\n", "\n")
        if any(ord(c) > 127 for c in text):
            raise SystemExit("install: source is not pure ASCII")
        write_atomic(dst, dump(text, "--bom" in argv, "--crlf" in argv))
        print(f"installed {dst} ({'BOM ' if '--bom' in argv else ''}{'CRLF' if '--crlf' in argv else 'LF'})")
        return 0
    if argv[0] == "export":            # dst copy in LF form, for editing
        _, _, _, text = load(argv[1])
        open(argv[2], "wb").write(text.encode("utf-8"))
        print(f"exported {argv[1]} -> {argv[2]} (LF)")
        return 0
    if argv[0] == "reinstall":         # edited LF copy back over dst, keeping dst's BOM + EOL
        src, dst = argv[1], argv[2]
        raw, bom, crlf, old = load(dst)
        new = open(src, "rb").read().decode("utf-8").replace("\r\n", "\n")
        added = sum(1 for c in new if ord(c) > 127) - sum(1 for c in old if ord(c) > 127)
        if added != 0:
            raise SystemExit(f"reinstall: non-ASCII character count changed by {added}, refusing")
        write_atomic(dst, dump(new, bom, crlf))
        print(f"reinstalled {dst} (bom={bom} crlf={crlf})")
        return 0
    if argv[0] == "apply":
        spec = json.load(open(argv[1], encoding="utf-8"))
        staged = []
        for path, pairs in spec["files"].items():
            raw, bom, crlf, text = load(path)
            new = text
            for find, repl in pairs:
                n = new.count(find)
                if n != 1:
                    raise SystemExit(f"{path}: find string matched {n} times, need 1: {find[:80]!r}")
                new = new.replace(find, repl, 1)
            added_na = sum(1 for c in "".join(r for _, r in pairs) if ord(c) > 127)
            removed_na = sum(1 for c in "".join(f for f, _ in pairs) if ord(c) > 127)
            data = dump(new, bom, crlf)
            # simple invariant: replacements are ASCII-only, so the non-ASCII byte count must not change
            if added_na:
                raise SystemExit(f"{path}: replacement text is not ASCII")
            if removed_na == 0 and nonascii(data) != nonascii(raw):
                raise SystemExit(f"{path}: non-ASCII byte count changed {nonascii(raw)} -> {nonascii(data)}")
            staged.append((path, data, bom, crlf))
        for path, data, bom, crlf in staged:
            write_atomic(path, data)
            print(f"patched {path} (bom={bom} crlf={crlf}, {len(data)} bytes)")
        return 0
    raise SystemExit(__doc__)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
