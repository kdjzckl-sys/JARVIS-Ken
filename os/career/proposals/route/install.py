"""One-shot installer for JARVIS plain-English routing. Run by Kenneth, not by an OS seat.

    py os\\career\\proposals\\route\\install.py --check   # show what would change, touch nothing
    py os\\career\\proposals\\route\\install.py           # install

1. Copies route.py to bin/agents/route.py.
2. Inserts the routing rule (claude-rule.md) into CLAUDE.md section 1a, after the "Don't invent a sixth OS" bullet.

Idempotent: running it twice changes nothing the second time. CLAUDE.md keeps its own encoding, BOM and line
endings (it's CRLF on this box). The only diff is the inserted lines. A backup goes to CLAUDE.md.bak-route before the first write.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / "CLAUDE.md").exists() and (p / "bin" / "agents" / "fleet.py").exists())
SRC_ROUTE, DST_ROUTE = HERE / "route.py", REPO / "bin" / "agents" / "route.py"
CLAUDE = REPO / "CLAUDE.md"
ANCHOR = "- **Don't invent a sixth OS"
MARK = "**Routing on request: no command needed"


def main() -> int:
    check = "--check" in sys.argv
    rule = (HERE / "claude-rule.md").read_text(encoding="utf-8").strip("\n")

    # 1. route.py
    if DST_ROUTE.exists() and DST_ROUTE.read_bytes() == SRC_ROUTE.read_bytes():
        print("route.py: already installed")
    else:
        print("route.py: %s -> %s" % ("would copy" if check else "copying", DST_ROUTE.relative_to(REPO)))
        if not check:
            shutil.copyfile(SRC_ROUTE, DST_ROUTE)

    # 2. CLAUDE.md
    raw = CLAUDE.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw[3:].decode("utf-8") if bom else raw.decode("utf-8")
    nl = "\r\n" if "\r\n" in text else "\n"      # keep the file's own line endings (it's CRLF on this box)
    if MARK in text:
        print("CLAUDE.md: rule already present")
    else:
        lines = text.split(nl)
        at = [i for i, l in enumerate(lines) if l.startswith(ANCHOR)]
        if len(at) != 1:
            print("CLAUDE.md: anchor bullet found %d times (need exactly 1). Nothing changed. Paste claude-rule.md by hand." % len(at))
            return 2
        print("CLAUDE.md: %s rule after line %d (the 'Don't invent a sixth OS' bullet)"
              % ("would insert" if check else "inserting", at[0] + 1))
        if not check:
            bak = CLAUDE.with_name("CLAUDE.md.bak-route")
            if not bak.exists():
                shutil.copyfile(CLAUDE, bak)
            lines[at[0] + 1:at[0] + 1] = rule.split("\n")
            CLAUDE.write_bytes((b"\xef\xbb\xbf" if bom else b"") + nl.join(lines).encode("utf-8"))

    if not check:
        r = __import__("subprocess").run([sys.executable, str(DST_ROUTE), "anvil",
                                          "os/career/proposals/2026-10-01-walls-anchor-bug.md", "--dry-run"],
                                         capture_output=True, text=True, cwd=str(REPO))
        ok = r.returncode in (0, 3) and ("would open ANVIL" in r.stdout or "ALREADY OPEN" in r.stdout)
        print("self-test: %s" % ("PASS" if ok else "FAIL\n" + r.stdout + r.stderr))
        print("Done. In JARVIS, say: route the walls bug brief to anvil, and the Auctus sender brief to torque.")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
