"""PreToolUse guard for Bash|PowerShell: block inline code that writes a file and carries a backslash escape.

Why: an escape like backslash-b or backslash-a inside code written through a shell heredoc or
`python -c` collapses into an invisible control byte (backspace, BEL, bare CR) in the file it writes.
It happened five times between 2026-08-04 and 2026-10-09 while a memory note warned against it
(memory/project_shell_patch_escape_collapse.md). A remembered trap needs a structural guard, so the
fix is the write path: author the script with the Write tool, then run it.

Blocks only when all three hold:
  1. inline code: a heredoc (<<) or an inline interpreter (python -c, python -, node -e, perl -e)
  2. a collapsing escape: backslash + one of a b f n r t v, an octal digit, x + 2 hex, or a double backslash
  3. a file write: open(..., 'w'/'a'/'x'), .write(, write_text, Set-Content, Out-File, a > redirect to a file, tee

Wired in .claude/settings.json as a PreToolUse hook matching Bash|PowerShell.
Exit 2 = block (stderr is returned to Claude). Any crash exits 0: a broken guard must never block every shell call.
"""
import json
import re
import sys

BS = chr(92)

INLINE = re.compile(
    r"<<"
    r"|\b(?:python3?|py)(?:\.exe)?\s+(?:-[IBEsSu]+\s+)*(?:-c\b|-(?=\s|$))"
    r"|\bnode(?:\.exe)?\s+(?:-e|-p|--eval|--print)\b"
    r"|\bperl\s+-[a-zA-Z]*e\b"
)

ESCAPE = re.compile(re.escape(BS) + r"(?:[abfnrtv0-7]|x[0-9a-fA-F]{2}|" + re.escape(BS) + r")")

WRITE = re.compile(
    r"open\([^)]*?,\s*(?:mode\s*=\s*)?['\"][rb+]*[wax]"
    r"|\.write\(|\.writelines\(|write_text\(|write_bytes\("
    r"|Set-Content|Add-Content|Out-File|WriteAll(?:Text|Bytes|Lines)"
    r"|writeFile(?:Sync)?\(|appendFile(?:Sync)?\("
    r"|\btee\b"
    r"|(?<![-=0-9&>])>{1,2}(?![=&>])\s*(?!/dev/null\b|\$null\b|NUL\b)[^\s;|&)]+"
)


def main():
    raw = sys.stdin.read()
    if not raw.strip():
        return 0
    payload = json.loads(raw)
    cmd = (payload.get("tool_input") or {}).get("command") or ""
    if not cmd:
        return 0
    if not INLINE.search(cmd):
        return 0
    esc = ESCAPE.search(cmd)
    if not esc:
        return 0
    if not WRITE.search(cmd):
        return 0
    start = max(0, esc.start() - 30)
    sample = cmd[start:esc.end() + 30].replace("\n", " ")
    sys.stderr.write(
        "escape-guard: blocked. This command runs inline code (heredoc, python -c, node -e) that writes a file "
        "and contains the escape " + repr(esc.group(0)) + " near: ..." + sample + "...\n"
        "Escapes like that collapse into invisible control bytes in the written file "
        "(memory/project_shell_patch_escape_collapse.md). Do this instead: write the script with the Write tool "
        "(in content it writes, build a backslash from chr(92)), then run the script file. "
        "For an in-place text change, use the Edit tool. If the backslashes are only in a path, "
        "write the path with forward slashes (C:/Users/...) and the command passes.\n"
    )
    return 2


if __name__ == "__main__":
    try:
        code = main()
    except Exception:
        code = 0
    sys.exit(code)
