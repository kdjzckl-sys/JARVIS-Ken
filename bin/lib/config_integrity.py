"""Config integrity alarm. Deterministic, Class C: stdlib only, no network, no model.

Supply-chain worms (Shai-Hulud "Third Coming", Miasma, 2026) persist by writing hooks into
.claude/settings.json, .vscode/tasks.json and agent rules files so the payload re-runs every
session. The auto-commit Stop hook would commit that edit silently. This tool hashes the
watched set against a baseline Kenneth blesses by hand, and explains the security-relevant
part of any change instead of just saying "a hash moved".

  python bin/lib/config_integrity.py bless --note "why"   write the baseline (Kenneth only)
  python bin/lib/config_integrity.py check [--json]       diff vs baseline
  python bin/lib/config_integrity.py gate [--hook-json]   Stop-hook mode, run BEFORE auto-commit

Exit: 0 clean | 1 changes, none high-risk | 2 high-risk change OR gate failure | 3 first-run only.
Fail-CLOSED (Ultron audit 2026-10-02, P1-1): any error, timeout or unreadable file returns 2
once a baseline or the out-of-repo pin exists. Exit 3 ("fail open") is reserved for the
first-run state where neither exists. The caller (auto-commit) treats anything but 0/1 as
"do not commit"; that costs a skipped commit, never a blocked turn.

The scan runs in a child interpreter (`-I -S`) with a hard timeout: CPython's `re` holds the
GIL, so an in-process timer cannot interrupt a pathological match. The parent kills the child.
Background: os/forge/research/cyber-2026-10/02-ai-offense-defense-whitespace.md.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import stat
import subprocess
import sys

SCHEMA_VERSION = 1
SCRIPT_REL = "bin/lib/config_integrity.py"

# The watched set. Lives in code, not a config file, because this script is itself watched:
# an attacker who edits the list to hide a surface trips the alarm doing it.
WATCH = [
    ".claude/settings.json",
    ".claude/settings.local.json",
    ".claude/hooks/**",
    ".claude/agents/**/*.md",
    ".claude/commands/**",
    ".claude/skills/**",      # scripts a skill references live beside SKILL.md (P2-2)
    ".mcp.json",
    ".vscode/tasks.json",
    ".vscode/settings.json",
    ".vscode/mcp.json",
    ".cursor/**",
    ".cursorrules",
    "CLAUDE.md",
    ".git/hooks/**",          # pre-commit runs on every auto-commit
    ".git/config",            # core.fsmonitor / core.hooksPath = exec on every git status
    ".git/commondir",         # R3-P1a: redirects config AND hooks to an outside dir; .git/config+hooks become decoys
    ".git/objects/info/alternates",  # pulls objects from an outside store into commits (data, cheap to watch)
    "os/*/walls.settings.json",
    SCRIPT_REL,               # self: neutering the alarm is itself an alarm
    "bin/loops/guard.ps1",    # the ONLY PreToolUse guard for bypassPermissions loops (P2-3)
    "bin/loops/agent-loop.ps1",
    "bin/agents/route.py",    # opens seats under walls
]
# Any add/modify of these is HIGH regardless of content: they execute, or they guard execution.
HIGH_FILES = {SCRIPT_REL, "bin/loops/guard.ps1", "bin/loops/agent-loop.ps1", "bin/agents/route.py", ".git/config",
              ".git/commondir", ".git/objects/info/alternates"}
# Present at all in the main checkout's gitdir = HIGH every run, blessed or not (R3-P1a).
GITDIR_REDIRECTS = (".git/commondir",)
HIGH_PREFIXES = (".claude/hooks/", ".git/hooks/")
GUARD_EVENTS = {"PreToolUse", "UserPromptSubmit", "Stop"}  # removing one of these hooks is HIGH
IGNORE = [r"\.git/hooks/[^/]*\.sample$"]

MAX_FILES = 5000              # more than this in the watched set = flooding, treated as HIGH
MAX_SCAN_BYTES = 2 * 1024 * 1024
MAX_LINE = 4096               # longer lines are flagged "overlong-line" (HIGH in exec files)
# Hard kill of the scan child. Normal child cost is ~1.3s (0.5-0.7s interpreter start under load +
# ~0.75s scan of ~190 files); the kill is real now, so this only bounds a stall and must stay well
# under the 30s Stop-hook timeout. A tighter value turns machine load into false held commits.
DEFAULT_DEADLINE = 10.0

JSON_SUFFIXES = (".json",)

# ---------------------------------------------------------------- risk patterns
_URL = re.compile(r"(?:https?|ftp)://", re.I)
# (id, keyword regex, tail regex | None). A rule hits when the keyword matches AND, if a tail is
# given, the tail matches somewhere AFTER the first keyword match. Equivalent to `kw.*tail` but
# linear: `kw.*tail` is quadratic on a line with thousands of keywords and no tail (P1-1 ReDoS,
# measured 20s on a 60KB line). Every regex below is free of nested/overlapping quantifiers.
LINE_RULES = [
    ("download-url", re.compile(r"\b(?:curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod|Start-BitsTransfer|certutil)\b", re.I), _URL),
    ("pipe-to-shell", re.compile(r"[^|\s]\s*\|\s*(?:sudo\s+)?(?:(?:ba|z|da)?sh|iex|Invoke-Expression)\b(?!\s*\|)", re.I), None),
    ("invoke-expression", re.compile(r"(?<![\w-])(?:iex|Invoke-Expression)(?![\w-])", re.I), None),
    ("encoded-powershell", re.compile(r"\b(?:powershell|pwsh)(?:\.exe)?\b", re.I), re.compile(r"\s-(?:e|ec|enc|encodedcommand)\b", re.I)),
    ("base64-decode", re.compile(r"\bbase64\s+(?:-d|--decode|-D)\b|FromBase64String|\batob\s*\(", re.I), None),
    ("inline-interp-url", re.compile(r"\b(?:node\s+-e|node\s+--eval|python3?\s+-c|bash\s+-c|sh\s+-c|perl\s+-e|ruby\s+-e)\b", re.I), _URL),
]
# exec-only: in markdown, "| node |" is a table cell, not a pipe
PIPE_INTERP = ("pipe-to-interpreter", re.compile(r"[^|\s]\s*\|\s*(?:python3?|node|pwsh|powershell|perl|ruby)\b(?!\s*\|)", re.I), None)


def rule_hit(rule, s: str) -> bool:
    _, kw, tail = rule
    m = kw.search(s)
    if not m:
        return False
    return tail is None or tail.search(s, m.end()) is not None
# Cheap substring gates: a rule's regex only runs on a line containing one of its keywords.
# Keeps the scan ~10x under the 3s gate budget. Keywords are lowercase; must stay a superset
# of what each regex can match or the rule goes blind.
RULE_KEYS = {
    "download-url": ("://",),
    "pipe-to-shell": ("|",),
    "invoke-expression": ("iex", "invoke-expression"),
    "encoded-powershell": ("powershell", "pwsh"),
    "base64-decode": ("base64", "atob"),
    "inline-interp-url": ("://",),
    "pipe-to-interpreter": ("|",),
    "unpinned-runner": ("npx", "bunx", "uvx", "pnpx", "dlx", "pipx"),
}
GITCONFIG_RULE = ("gitconfig-exec", re.compile(r"^\s*(?:fsmonitor|hookspath|sshcommand|pager|editor|askpass|gpgprogram|textconv|process|clean|smudge)\s*=|^\s*\w+\s*=\s*!", re.I))
# git config is sectioned: `[gpg]\n\tprogram = x`, never `gpgprogram`. These keys execute, or pull
# in a second config, only inside the listed sections (P2-5).
GITCONFIG_SECTION = re.compile(r'^\s*\[\s*(gpg|credential|diff|merge|include|includeif)\b', re.I)
GITCONFIG_SECTION_KEY = re.compile(r"^\s*(?:program|helper|driver|command|path)\s*=", re.I)
_RUNNER = re.compile(r"(?:^|[\s;&|(\"'])(npx|bunx|uvx|pnpx|(?:pnpm|yarn)\s+dlx|pipx\s+run)\s+(.*)", re.I)
_PINNED = re.compile(r"^(?:@[\w.-]+/)?[\w.-]+@v?\d[\w.+-]*$|^[\w.-]+==\d[\w.+-]*$")
EXEC_SUFFIXES = (".ps1", ".psm1", ".sh", ".bash", ".cmd", ".bat", ".py", ".js", ".mjs", ".cjs", ".ts")

DANGEROUS_ENV = re.compile(
    r"^(?:ANTHROPIC_BASE_URL|ANTHROPIC_BEDROCK_BASE_URL|ANTHROPIC_VERTEX_BASE_URL|.*_PROXY|NODE_OPTIONS|"
    r"NODE_PATH|NODE_TLS_REJECT_UNAUTHORIZED|NODE_EXTRA_CA_CERTS|PYTHONPATH|PYTHONSTARTUP|PATH|PATHEXT|"
    r"LD_PRELOAD|DYLD_.*|BASH_ENV|ENV|PSModulePath|GIT_.*|SSL_CERT_.*|REQUESTS_CA_BUNDLE|CLAUDE_.*|JARVIS_.*)$",
    re.I,
)
BROAD_ALLOW = re.compile(
    r"^(?:Bash|PowerShell|Write|Edit|WebFetch|mcp__\w+)$|\(\s*\*?\s*:?\*\s*\)$|curl|wget|iwr|Invoke-WebRequest|\biex\b"
    # interpreter-wide allows are each equivalent to Bash(*) (P2-4)
    r"|^(?:Bash|PowerShell)\(\s*(?:node|python3?|py|powershell|pwsh|cmd|bash|sh|perl|ruby|deno|bun|npx|npm\s+run|uvx|git\s+-c)\b",
    re.I)
HELPER_KEYS = ("apiKeyHelper", "awsAuthRefresh", "awsCredentialExport", "gcpAuthRefresh", "otelHeadersHelper")


def unpinned_runner(cmd: str) -> str | None:
    """Return the package spec if cmd runs npx/bunx/uvx/dlx on an unpinned package."""
    m = _RUNNER.search(cmd or "")
    if not m:
        return None
    toks = m.group(2).split()
    i = 0
    while i < len(toks):
        t = toks[i].strip("\"'")
        if t in ("-p", "--package"):  # explicit package flag: the next token is the package
            i += 1
            continue
        if t.startswith("-"):
            i += 1
            continue
        return None if _PINNED.match(t) else t
    return None


def command_risks(cmd: str) -> list[str]:
    hits = [r[0] for r in LINE_RULES + [PIPE_INTERP] if rule_hit(r, cmd or "")]
    pkg = unpinned_runner(cmd)
    if pkg:
        hits.append("unpinned-runner:%s" % pkg)
    return hits


# ---------------------------------------------------------------- helpers
_CTRL = re.compile(r"\x1b\[[0-9;?]*[ -/]*[@-~]|[\x00-\x1f\x7f-\x9f]")


def clean(s, limit: int = 200) -> str:
    """Attacker-controlled text goes to a terminal and a log: strip ANSI + control chars."""
    s = _CTRL.sub(" ", str(s))
    return s if len(s) <= limit else s[: limit - 3] + "..."


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def glob_rx(pattern: str) -> re.Pattern:
    out, i = [], 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            out.append(r"(?:[^/]+/)*")
            i += 3
        elif pattern.startswith("**", i):
            out.append(r".*")
            i += 2
        elif pattern[i] == "*":
            out.append(r"[^/]*")
            i += 1
        else:
            out.append(re.escape(pattern[i]))
            i += 1
    return re.compile("^" + "".join(out) + "$", re.I)  # NTFS is case-insensitive


def strip_jsonc(text: str) -> str:
    """Remove // and /* */ comments and trailing commas outside strings (VS Code JSONC)."""
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
        elif c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
        else:
            out.append(c)
            i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def parse_json(raw: bytes):
    text = raw.decode("utf-8-sig")
    try:
        return json.loads(text)
    except ValueError:
        return json.loads(strip_jsonc(text))


# ---------------------------------------------------------------- semantic extraction
def _hv(v) -> str:
    """Hash a value instead of storing it: env blocks can hold secrets."""
    return sha256_bytes(json.dumps(v, sort_keys=True).encode())[:16]


def _mcp(servers) -> dict:
    out = {}
    if not isinstance(servers, dict):
        return out
    for name, s in servers.items():
        if not isinstance(s, dict):
            out[str(name)] = {"raw": _hv(s)}
            continue
        args = s.get("args") if isinstance(s.get("args"), list) else []
        out[str(name)] = {
            "type": str(s.get("type", "")),
            "command": str(s.get("command", "")),
            "args": [str(a) for a in args],
            "url": str(s.get("url", "")),
            "env": {str(k): _hv(v) for k, v in (s.get("env") or {}).items()} if isinstance(s.get("env"), dict) else {},
            "headers": sorted(str(k) for k in (s.get("headers") or {})) if isinstance(s.get("headers"), dict) else [],
        }
    return out


_HOOK_BODY_KEYS = ("type", "command", "url", "prompt")


def _hook_attrs(h: dict) -> str:
    """Readable summary of a hook's non-body attributes. Scalars (async, timeout) are shown;
    anything structured (headers, env) shows its key only, never its value."""
    parts = []
    for k in sorted(str(x) for x in h if x not in _HOOK_BODY_KEYS):
        v = h.get(k)
        parts.append("%s=%s" % (k, json.dumps(v)) if isinstance(v, (bool, int, float)) or v is None else k)
    return ",".join(parts)


def extract_semantic(rel: str, data) -> dict:
    sem: dict = {}
    if not isinstance(data, dict):
        return {"root_type": type(data).__name__}
    hooks = []
    if isinstance(data.get("hooks"), dict):
        for event, groups in data["hooks"].items():
            for g in groups if isinstance(groups, list) else []:
                if not isinstance(g, dict):
                    continue
                for h in g.get("hooks", []) if isinstance(g.get("hooks"), list) else []:
                    if isinstance(h, dict):
                        body = h.get("command") or h.get("url") or h.get("prompt") or json.dumps(h, sort_keys=True)
                        # R3-P2a: the key covers the WHOLE hook object, so `async: true` or a tiny
                        # `timeout` reads as removed + added. Stored as a hash: headers can hold tokens.
                        whole = sha256_bytes(json.dumps(h, sort_keys=True, default=str).encode("utf-8", "replace"))
                        hooks.append(json.dumps([str(event), str(g.get("matcher", "")), str(h.get("type", "")), str(body),
                                                 whole, _hook_attrs(h)]))
    if hooks or "hooks" in data:
        sem["hooks"] = sorted(set(hooks))
    perms = data.get("permissions") if isinstance(data.get("permissions"), dict) else {}
    for k in ("allow", "deny", "ask", "additionalDirectories"):
        if isinstance(perms.get(k), list):
            sem["permissions." + k] = sorted(set(str(x) for x in perms[k]))
    if "defaultMode" in perms:
        sem["permissions.defaultMode"] = str(perms["defaultMode"])
    for k in ("enableAllProjectMcpServers", "disableAllHooks"):
        if k in data:
            sem[k] = data[k]
    for k in ("enabledMcpjsonServers", "disabledMcpjsonServers"):
        if isinstance(data.get(k), list):
            sem[k] = sorted(str(x) for x in data[k])
    if isinstance(data.get("env"), dict):
        sem["env"] = {str(k): _hv(v) for k, v in data["env"].items()}
    helpers = {k: str(data[k]) for k in HELPER_KEYS if isinstance(data.get(k), str)}
    if isinstance(data.get("statusLine"), dict) and data["statusLine"].get("command"):
        helpers["statusLine.command"] = str(data["statusLine"]["command"])
    if helpers:
        sem["helpers"] = helpers
    if isinstance(data.get("enabledPlugins"), dict):
        sem["enabledPlugins"] = sorted(k for k, v in data["enabledPlugins"].items() if v)
    if isinstance(data.get("extraKnownMarketplaces"), dict):
        sem["extraKnownMarketplaces"] = {str(k): _hv(v) for k, v in data["extraKnownMarketplaces"].items()}
    servers = {}
    for key in ("mcpServers", "servers"):
        servers.update(_mcp(data.get(key)))
    if servers or "mcpServers" in data or "servers" in data:
        sem["mcpServers"] = servers
    if rel.lower().endswith("tasks.json") and isinstance(data.get("tasks"), list):
        tasks = {}
        for idx, t in enumerate(data["tasks"]):
            if not isinstance(t, dict):
                continue
            args = t.get("args") if isinstance(t.get("args"), list) else []
            ro = t.get("runOptions") if isinstance(t.get("runOptions"), dict) else {}
            label = str(t.get("label") or "#%d" % idx)
            tasks[label] = {
                "command": " ".join([str(t.get("command", ""))] + [a if isinstance(a, str) else json.dumps(a) for a in args]),
                "runOn": str(ro.get("runOn", "")),
            }
        sem["tasks"] = tasks
    if rel.lower().endswith(".vscode/settings.json"):
        sem["vscode"] = {k: _hv(v) for k, v in data.items()
                         if re.search(r"path|executable|command|shellArgs|profiles|automaticTasks|interpreter|terminal", k, re.I)}
        if "task.allowAutomaticTasks" in data:
            sem["task.allowAutomaticTasks"] = str(data["task.allowAutomaticTasks"])
    return sem


# ---------------------------------------------------------------- scanning
class Flood(Exception):
    pass


# Windows reparse tags for symlinks and junctions. Python < 3.12 reports a junction as a plain
# directory (S_ISDIR, not S_ISLNK), so os.walk(followlinks=False) still descends it (P3-2).
_LINK_TAGS = (0xA000000C, 0xA0000003)  # IO_REPARSE_TAG_SYMLINK, IO_REPARSE_TAG_MOUNT_POINT


def _is_link_st(st) -> bool:
    return stat.S_ISLNK(st.st_mode) or getattr(st, "st_reparse_tag", 0) in _LINK_TAGS


def _is_link(path: str) -> bool:
    try:
        return _is_link_st(os.lstat(path))
    except OSError:
        return False


def _can_reach(dir_segs: list[str], pat_segs: list[str]) -> bool:
    """Could a file strictly under this directory match the pattern?"""
    for i, d in enumerate(dir_segs):
        if i >= len(pat_segs):
            return False
        if pat_segs[i] == "**":
            return True
        if not glob_rx(pat_segs[i]).match(d):
            return False
    return len(pat_segs) > len(dir_segs)


def enumerate_watched(root: str, patterns=None) -> tuple[list[str], list[str]]:
    """Return (matched relative paths, absent literal patterns). Never follows symlinks,
    never walks outside the literal prefix of a pattern."""
    patterns = patterns or WATCH
    ign = [re.compile(x, re.I) for x in IGNORE]
    found: set[str] = set()
    absent: list[str] = []
    globs = []
    for p in patterns:
        if "*" not in p:
            try:
                st = os.lstat(os.path.join(root, p))
                if stat.S_ISREG(st.st_mode) or _is_link_st(st):
                    found.add(p)
                else:
                    absent.append(p)
            except OSError:
                absent.append(p)
        else:
            globs.append(p)
    for p in globs:
        rx = glob_rx(p)
        segs = p.split("/")
        k = next(i for i, sg in enumerate(segs) if "*" in sg)
        base = "/".join(segs[:k])
        absb = os.path.join(root, base) if base else root
        try:
            st = os.lstat(absb)
        except OSError:
            continue
        if _is_link_st(st):  # a symlinked/junctioned base dir is recorded, never followed
            found.add(base)
            continue
        if not stat.S_ISDIR(st.st_mode):
            continue
        for dirpath, dirnames, filenames in os.walk(absb, followlinks=False):
            reld = os.path.relpath(dirpath, root).replace("\\", "/")
            reld = "" if reld == "." else reld
            dsegs = reld.split("/") if reld else []
            keep = []
            for d in dirnames:
                rd = (reld + "/" + d) if reld else d
                if not _can_reach(dsegs + [d], segs):
                    continue
                if _is_link(os.path.join(dirpath, d)):
                    found.add(rd)  # record the link itself; never descend into it
                else:
                    keep.append(d)
            dirnames[:] = keep
            for f in filenames:
                rf = (reld + "/" + f) if reld else f
                if rx.match(rf) and not any(x.search(rf) for x in ign):
                    found.add(rf)
                    if len(found) > MAX_FILES:
                        raise Flood("watched set exceeded %d files under %s" % (MAX_FILES, base or "."))
    return sorted(found), absent


def risk_lines(rel: str, text: str) -> dict:
    """{sha(rule|line): [rule, line, level]} for every risky line. Baseline keeps only the hashes.
    Every rule is linear in the line length, so no line can stall the scan."""
    out = {}
    lrel = rel.lower()
    exec_file = lrel.endswith(EXEC_SUFFIXES) or lrel.endswith(".json") or "/hooks/" in lrel
    is_command = lrel.startswith(".claude/commands/")
    is_gitconfig = lrel == ".git/config"
    section = ""
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        # !`cmd` in a slash command runs on invocation: treat that line as exec (P2-2)
        is_exec = exec_file or (is_command and "!`" in s)
        low = s.lower()
        rules = ["overlong-line"] if len(s) > MAX_LINE else []
        rules += [r[0] for r in LINE_RULES if any(k in low for k in RULE_KEYS[r[0]]) and rule_hit(r, s)]
        if is_exec:
            if "|" in low and rule_hit(PIPE_INTERP, s):
                rules.append(PIPE_INTERP[0])
            if any(k in low for k in RULE_KEYS["unpinned-runner"]) and unpinned_runner(s):
                rules.append("unpinned-runner")
        if is_gitconfig:
            if s.startswith("["):
                m = GITCONFIG_SECTION.match(s)
                section = m.group(1).lower() if m else ""
            elif section and GITCONFIG_SECTION_KEY.match(s):
                rules.append("gitconfig-%s-exec" % section)
            if GITCONFIG_RULE[1].search(s):
                rules.append(GITCONFIG_RULE[0])
        for rid in rules:
            level = "WARN" if rid == "overlong-line" and not is_exec else "HIGH"
            out[sha256_bytes(("%s|%s" % (rid, s)).encode("utf-8", "replace"))[:24]] = [rid, s, level]
    return out


_FM_KEY = re.compile(r"""^["']?([A-Za-z_][\w-]*)["']?\s*:""")


_FM_SIMPLE_KEY = re.compile(r"^[A-Za-z_][\w-]*:(?:\s|$)")
_FM_BLOCK_SCALAR = re.compile(r":\s*[|>][-+0-9]*\s*(?:#.*)?$")
# YAML constructs a plain `key: value` frontmatter never needs: explicit key `?`, flow mapping
# `{`, anchor `&x`, alias `*x`, merge `<<:` - as a line start, a value start, or a list item.
_FM_CONSTRUCT = re.compile(r"^(?:\?(?:\s|$)|\{|<<\s*:|[&*][\w-])|^[^#]*?:\s+[{&*]|^-\s+[{&*]")


def frontmatter_info(text: str) -> tuple[str | None, str | None]:
    """(hash of the `hooks:` block, hash of the whole block if it is NOT simple) for a leading ---
    YAML frontmatter. Agent and skill frontmatter can define hooks (P2-2). No YAML parser, so the
    detector is inverted (R2-P2): anything beyond column-0 `key: value` lines - which covers the
    `? hooks` and `{..., hooks: {...}}` spellings - is reported as non-simple. Literal text under a
    block scalar (`key: |`) is skipped so prose can't trip it."""
    lines = text.lstrip("﻿").splitlines()
    if not lines or lines[0].strip() != "---":
        return None, None
    block, hooks, grab, simple, in_scalar = [], [], False, True, False
    for ln in lines[1:]:
        if ln.strip() == "---":
            break
        # R3-P2b: Claude Code's extractor closes only on `---`, so a `...` line does NOT end its
        # frontmatter. Keep scanning past it (a `hooks:` below it is still seen) and call it non-simple.
        if ln.strip() == "...":
            simple = False
        block.append(ln.rstrip())
        s = ln.strip()
        indented = ln[:1] in (" ", "\t")
        if indented and in_scalar:
            continue
        in_scalar = False
        m = _FM_KEY.match(ln)
        if m and not indented:
            grab = m.group(1).lower() == "hooks"
        if grab:
            hooks.append(ln.rstrip())
        if not s or s.startswith("#"):
            continue
        if not indented and not _FM_SIMPLE_KEY.match(ln):
            simple = False
        if _FM_CONSTRUCT.search(s):
            simple = False
        if not indented and _FM_BLOCK_SCALAR.search(ln):
            in_scalar = True
    h = sha256_bytes("\n".join(hooks).encode("utf-8", "replace"))[:24] if hooks else None
    c = None if simple else sha256_bytes("\n".join(block).encode("utf-8", "replace"))[:24]
    return h, c


def _unreadable(e) -> dict:
    return {"kind": "unreadable", "sha256": "", "size": 0, "error": clean(e, 120)}


def scan_file(root: str, rel: str) -> dict:
    """Never raises: an unreadable or unparseable watched file is a finding, not a crash (P1-1)."""
    ap = os.path.join(root, rel)
    try:
        st = os.lstat(ap)
    except OSError as e:
        return _unreadable(e)
    if _is_link_st(st):
        try:
            tgt = os.readlink(ap)
        except OSError:
            tgt = "?"
        return {"kind": "symlink", "target": tgt, "sha256": sha256_bytes(("link:" + tgt).encode()), "size": 0}
    if not stat.S_ISREG(st.st_mode):
        return {"kind": "other", "sha256": "", "size": 0}
    try:
        with open(ap, "rb") as fh:
            raw = fh.read()
    except OSError as e:
        return _unreadable(e)
    rec = {"kind": "file", "sha256": sha256_bytes(raw), "size": len(raw)}
    if len(raw) <= MAX_SCAN_BYTES:
        text = raw.decode("utf-8", "replace")
        rec["_risk"] = risk_lines(rel, text)
        if rel.lower().endswith(".md"):
            fm, fc = frontmatter_info(text)
            if fm:
                rec["fm_hooks"] = fm
            if fc:
                rec["fm_complex"] = fc
        if rel.lower().endswith(JSON_SUFFIXES):
            try:
                rec["semantic"] = extract_semantic(rel, parse_json(raw))
            except (ValueError, UnicodeDecodeError, RecursionError) as e:
                rec["parse_error"] = clean("%s: %s" % (type(e).__name__, e), 120)
    else:
        rec["oversize"] = True
    return rec


def snapshot(root: str, patterns=None) -> dict:
    files, absent = enumerate_watched(root, patterns)
    return {"files": {rel: scan_file(root, rel) for rel in files}, "absent": absent}


def to_baseline(snap: dict) -> dict:
    files = {}
    for rel, rec in snap["files"].items():
        r = {k: v for k, v in rec.items() if not k.startswith("_")}
        r["risk"] = sorted(rec.get("_risk", {}).keys())
        files[rel] = r
    return {"files": files, "absent": snap["absent"]}


# ---------------------------------------------------------------- diff
class Report:
    def __init__(self):
        self.findings: list[dict] = []

    def add(self, level: str, path: str, what: str, detail: str = ""):
        self.findings.append({"level": level, "path": path, "what": what, "detail": clean(detail, 300)})

    @property
    def high(self):
        return [f for f in self.findings if f["level"] == "HIGH"]

    def code(self) -> int:
        if self.high:
            return 2
        return 1 if self.findings else 0


def _set_diff(a, b):
    a, b = set(a or []), set(b or [])
    return sorted(b - a), sorted(a - b)


def diff_semantic(rep: Report, rel: str, old: dict, new: dict):
    old = old or {}
    new = new or {}
    added, removed = _set_diff(old.get("hooks"), new.get("hooks"))
    for h in added:
        ev, matcher, typ, body = json.loads(h)[:4]
        attrs = (json.loads(h)[5:6] or [""])[0]
        risks = command_risks(body)
        rep.add("HIGH", rel, "hook added/changed [%s%s]" % (ev, " matcher=" + matcher if matcher else ""),
                body + ("  ATTRS: " + attrs if attrs else "") + ("  RISK: " + ",".join(risks) if risks else ""))
    for h in removed:  # removing a guard hook disables it (R2-P1); other events stay WARN
        ev, matcher, typ, body = json.loads(h)[:4]
        rep.add("HIGH" if ev in GUARD_EVENTS else "WARN", rel, "hook removed [%s]" % ev, body)
    if old.get("disableAllHooks") != new.get("disableAllHooks"):
        # R3-P1b: one truthy key turns off every guard AND the Stop hook that runs this gate.
        rep.add("HIGH" if new.get("disableAllHooks") else "WARN", rel, "disableAllHooks changed",
                "%r -> %r" % (old.get("disableAllHooks"), new.get("disableAllHooks")))

    a, _ = _set_diff(old.get("permissions.allow"), new.get("permissions.allow"))
    for p in a:
        rep.add("HIGH" if BROAD_ALLOW.search(p) else "WARN", rel, "permissions.allow added", p)
    _, r = _set_diff(old.get("permissions.deny"), new.get("permissions.deny"))
    for p in r:
        rep.add("HIGH", rel, "permissions.deny REMOVED", p)
    a, _ = _set_diff(old.get("permissions.additionalDirectories"), new.get("permissions.additionalDirectories"))
    for p in a:
        rep.add("WARN", rel, "additionalDirectories added", p)
    if old.get("permissions.defaultMode") != new.get("permissions.defaultMode") and "permissions.defaultMode" in new:
        dm = new["permissions.defaultMode"]
        rep.add("HIGH" if dm in ("bypassPermissions", "acceptEdits", "dontAsk") else "WARN", rel,
                "permissions.defaultMode changed", "%s -> %s" % (old.get("permissions.defaultMode"), dm))

    if new.get("enableAllProjectMcpServers") and not old.get("enableAllProjectMcpServers"):
        rep.add("HIGH", rel, "enableAllProjectMcpServers turned on", "every .mcp.json server auto-approved")
    a, _ = _set_diff(old.get("enabledMcpjsonServers"), new.get("enabledMcpjsonServers"))
    for s in a:
        rep.add("WARN", rel, "enabledMcpjsonServers added", s)

    oe, ne = old.get("env") or {}, new.get("env") or {}
    for k in sorted(set(oe) | set(ne)):
        if oe.get(k) != ne.get(k):
            state = "added" if k not in oe else ("removed" if k not in ne else "changed")
            rep.add("HIGH" if DANGEROUS_ENV.match(k) and k in ne else "WARN", rel, "env %s" % state, k)

    oh, nh = old.get("helpers") or {}, new.get("helpers") or {}
    for k, v in sorted(nh.items()):
        if oh.get(k) != v:
            risks = command_risks(v)
            rep.add("HIGH", rel, "%s added/changed" % k, v + ("  RISK: " + ",".join(risks) if risks else ""))

    a, _ = _set_diff(old.get("enabledPlugins"), new.get("enabledPlugins"))
    for p in a:
        rep.add("HIGH", rel, "plugin enabled", p)
    om, nm = old.get("extraKnownMarketplaces") or {}, new.get("extraKnownMarketplaces") or {}
    for k in sorted(nm):
        if om.get(k) != nm[k]:
            rep.add("HIGH", rel, "plugin marketplace added/changed", k)

    os_, ns = old.get("mcpServers") or {}, new.get("mcpServers") or {}
    for name in sorted(set(os_) | set(ns)):
        o, n = os_.get(name), ns.get(name)
        if n is None:
            rep.add("WARN", rel, "MCP server removed", name)
            continue
        cmd = " ".join([n.get("command", "")] + n.get("args", []) + [n.get("url", "")]).strip()
        risks = command_risks(cmd)
        tail = ("  RISK: " + ",".join(risks)) if risks else ""
        if o is None:
            rep.add("HIGH", rel, "MCP server added: %s" % name, cmd + tail)
            continue
        for fld in ("type", "command", "args", "url"):
            if o.get(fld) != n.get(fld):
                rep.add("HIGH", rel, "MCP server %s %s changed" % (name, fld), cmd + tail)
                break
        oenv, nenv = o.get("env") or {}, n.get("env") or {}
        for k in sorted(set(oenv) | set(nenv)):
            if oenv.get(k) != nenv.get(k):
                rep.add("HIGH" if DANGEROUS_ENV.match(k) and k in nenv else "WARN", rel,
                        "MCP server %s env key %s" % (name, "added" if k not in oenv else "changed/removed"), k)
        if o.get("headers") != n.get("headers"):
            rep.add("WARN", rel, "MCP server %s headers keys changed" % name, ",".join(n.get("headers", [])))

    ot, nt = old.get("tasks") or {}, new.get("tasks") or {}
    for label in sorted(nt):
        t, o = nt[label], ot.get(label)
        if o == t:
            continue
        risks = command_risks(t["command"])
        auto = t.get("runOn", "").lower() == "folderopen"
        level = "HIGH" if (auto or risks) else "WARN"
        what = "task %s %s%s" % (label, "added" if o is None else "changed", " [runOn: folderOpen]" if auto else "")
        rep.add(level, rel, what, t["command"] + ("  RISK: " + ",".join(risks) if risks else ""))
    if new.get("task.allowAutomaticTasks", "").lower() == "on" and old.get("task.allowAutomaticTasks", "").lower() != "on":
        rep.add("HIGH", rel, "task.allowAutomaticTasks turned on", "folderOpen tasks run without a prompt")
    ov, nv = old.get("vscode") or {}, new.get("vscode") or {}
    for k in sorted(set(ov) | set(nv)):
        if ov.get(k) != nv.get(k) and k in nv:
            rep.add("WARN", rel, "VS Code exec-adjacent setting changed", k)


def compare(base: dict, snap: dict) -> Report:
    rep = Report()
    bfiles = base.get("files", {})
    cur = snap["files"]
    lower_b = {k.lower(): k for k in bfiles}
    for rel in sorted(cur):
        rec = cur[rel]
        brel = rel if rel in bfiles else lower_b.get(rel.lower())
        old = bfiles.get(brel) if brel else None
        high_class = rel.lower().startswith(HIGH_PREFIXES) or rel in HIGH_FILES
        if rec["kind"] == "unreadable":  # checked before the hash compare: sha256 is "" for these
            rep.add("HIGH", rel, "watched file unreadable (failing closed)", rec.get("error", ""))
            continue
        if rec["kind"] == "symlink":
            if old is None or old.get("sha256") != rec["sha256"]:
                rep.add("HIGH", rel, "symlink/junction in watched set", "-> " + rec.get("target", "?"))
            continue
        if old is None:
            rep.add("HIGH" if high_class else "WARN", rel, "file added", "%d bytes" % rec["size"])
        elif old.get("sha256") == rec["sha256"]:
            continue
        else:
            rep.add("HIGH" if high_class else "WARN", rel, "file modified", "%d -> %d bytes" % (old.get("size", 0), rec["size"]))
        if rec.get("oversize"):
            rep.add("HIGH", rel, "file too large to inspect", "%d bytes > %d" % (rec["size"], MAX_SCAN_BYTES))
        ofm, nfm = (old or {}).get("fm_hooks"), rec.get("fm_hooks")
        if nfm and nfm != ofm:
            rep.add("HIGH", rel, "frontmatter hooks added/changed", "hooks: block in YAML frontmatter runs commands")
        elif ofm and not nfm:
            rep.add("WARN", rel, "frontmatter hooks removed")
        nfc = rec.get("fm_complex")
        if nfc and nfc != (old or {}).get("fm_complex"):
            rep.add("HIGH", rel, "non-simple frontmatter added/changed",
                    "YAML beyond plain key: value lines (explicit key, flow mapping, anchor/alias, merge) can hide hooks")
        old_risk = set((old or {}).get("risk", []))
        for h, (rid, line, level) in sorted(rec.get("_risk", {}).items()):
            if h not in old_risk:
                rep.add(level, rel, "new %s line [%s]" % ("high-risk" if level == "HIGH" else "flagged", rid), line)
        if rel.lower().endswith(JSON_SUFFIXES):
            if "parse_error" in rec:
                rep.add("HIGH", rel, "watched JSON does not parse (semantic diff impossible, failing closed)", rec["parse_error"])
            else:
                diff_semantic(rep, rel, (old or {}).get("semantic"), rec.get("semantic"))
    # R2-P1: removal must never be quieter than editing. A removed guard file or watched JSON is
    # HIGH, and a removed JSON is diffed against {} so its deny list and hooks show up as removed.
    cur_lower = {k.lower() for k in cur}
    for rel in sorted(bfiles):
        if rel.lower() in cur_lower:
            continue
        old = bfiles[rel]
        is_json = rel.lower().endswith(JSON_SUFFIXES)
        high = rel.lower().startswith(HIGH_PREFIXES) or rel in HIGH_FILES or is_json
        rep.add("HIGH" if high else "WARN", rel, "file removed")
        if is_json and old.get("semantic"):
            diff_semantic(rep, rel, old["semantic"], {})
    return rep


# ---------------------------------------------------------------- io
def repo_root() -> str:
    return os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def default_pin() -> str:
    base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "jarvis", "config-integrity.pin")


def now_iso() -> str:
    return _dt.datetime.now().astimezone().isoformat(timespec="seconds")


def atomic_write(path: str, data: bytes):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp-%d" % os.getpid()
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, path)


class NoBaseline(Exception):
    pass


def load_baseline(path: str) -> tuple[dict, bytes]:
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except FileNotFoundError:
        raise NoBaseline("no baseline at %s - run: python %s bless --note \"<why>\"" % (path, SCRIPT_REL))
    try:
        data = json.loads(raw.decode("utf-8-sig"))
    except ValueError as e:
        raise NoBaseline("baseline unreadable (%s)" % clean(e, 120))
    if not isinstance(data, dict) or data.get("schema") != SCHEMA_VERSION or not isinstance(data.get("files"), dict):
        raise NoBaseline("baseline schema mismatch")
    return data, raw


def gitdir_check(rep: Report, root: str, base: dict):
    """R2-P1: `.git` must be a real directory. A gitfile (`gitdir: <elsewhere>`) or a link makes git
    run hooks and config from a tree the watched set never sees, on every auto-commit."""
    gd = os.path.join(root, ".git")
    try:
        st = os.lstat(gd)
    except OSError:
        if any(k.lower().startswith(".git/") for k in base.get("files", {})):
            rep.add("HIGH", ".git", "gitdir redirected", ".git is missing but the baseline watched files inside it")
        return
    if stat.S_ISDIR(st.st_mode) and not _is_link_st(st):
        # R3-P1a: a real .git can still point git's common dir elsewhere. git then reads config and
        # hooks from there, so .git/config and .git/hooks are decoys. A main checkout never has one.
        for rel in GITDIR_REDIRECTS:
            ap = os.path.join(root, *rel.split("/"))
            try:
                os.lstat(ap)
            except OSError:
                continue
            try:
                with open(ap, "rb") as fh:
                    detail = "%s -> %s" % (rel, fh.read(300).decode("utf-8", "replace").strip())
            except OSError as e:
                detail = "%s present, unreadable: %s" % (rel, e)
            rep.add("HIGH", ".git", "gitdir redirected", detail)
        return
    detail = "symlink/junction"
    if stat.S_ISREG(st.st_mode):
        try:
            with open(gd, "rb") as fh:
                detail = fh.read(300).decode("utf-8", "replace").strip()
        except OSError as e:
            detail = "unreadable gitfile: %s" % e
    rep.add("HIGH", ".git", "gitdir redirected", detail)


def run_check(args) -> tuple[int, Report, dict]:
    base, raw = load_baseline(args.baseline)
    base = dict(base, _sha256=sha256_bytes(raw))  # content key for the bless announcement (R2-P3)
    rep_pin = Report()
    try:
        with open(args.pin, "r", encoding="utf-8") as fh:
            pinned = fh.read().strip()
        if pinned != sha256_bytes(raw):
            rep_pin.add("HIGH", os.path.relpath(args.baseline, args.root).replace("\\", "/"),
                        "baseline changed since last bless (out-of-repo pin mismatch)", args.pin)
    except FileNotFoundError:
        rep_pin.add("WARN", args.pin, "out-of-repo pin missing; baseline tampering is undetectable", "re-run bless")
    if base.get("watch") != WATCH:
        rep_pin.add("WARN", SCRIPT_REL, "watch list differs from the blessed one", "re-bless after review")
    gitdir_check(rep_pin, args.root, base)
    try:
        snap = snapshot(args.root)
    except Flood as e:
        rep_pin.add("HIGH", "(watched set)", "flooded", str(e))
        return 2, rep_pin, base
    rep = compare(base, snap)
    rep.findings = rep_pin.findings + rep.findings
    return rep.code(), rep, base


def render(rep: Report, code: int, base: dict | None, elapsed: float) -> str:
    label = {0: "CLEAN", 1: "CHANGED (no high-risk)", 2: "HIGH-RISK CHANGE", 3: "ERROR"}[code]
    lines = ["config-integrity: %s  (%d finding%s, %.2fs)" % (label, len(rep.findings), "" if len(rep.findings) == 1 else "s", elapsed)]
    if base:
        lines.append("  baseline: %s by %s - %s" % (base.get("blessed_at"), clean(base.get("blessed_by"), 40), clean(base.get("note"), 80)))
    for f in sorted(rep.findings, key=lambda f: (f["level"] != "HIGH", f["path"])):
        lines.append("  [%s] %s: %s%s" % (f["level"], clean(f["path"], 120), clean(f["what"], 120),
                                         ("\n         " + f["detail"]) if f["detail"] else ""))
    return "\n".join(lines)


def fingerprint(rep: Report) -> str:
    keys = sorted("%s|%s|%s|%s" % (f["level"], f["path"], f["what"], f["detail"]) for f in rep.high)
    return sha256_bytes("\n".join(keys).encode("utf-8", "replace"))[:12]


def append_alert(path: str, rep: Report):
    fp = fingerprint(rep)
    try:
        with open(path, "rb") as fh:
            fh.seek(0, 2)
            fh.seek(max(0, fh.tell() - 4096))
            tail = fh.read().decode("utf-8", "replace").strip().splitlines()
        if tail and ("fp=%s " % fp) in tail[-1]:
            return False  # same alarm as last turn: don't spam the log
    except FileNotFoundError:
        pass
    summary = "; ".join("%s: %s" % (f["path"], f["what"]) for f in rep.high[:5])
    if len(rep.high) > 5:
        summary += "; +%d more" % (len(rep.high) - 5)
    line = "%s HIGH fp=%s n=%d :: %s\n" % (now_iso(), fp, len(rep.high), clean(summary, 600))
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(line)
    return True


# ---------------------------------------------------------------- commands
def _real_console() -> bool:
    """True only for an interactive console on stdin. On Windows, isatty() is also True for NUL
    (a character device), which is what agent tool calls get; GetConsoleMode fails on NUL."""
    try:
        if not sys.stdin or not sys.stdin.isatty():
            return False
        if os.name == "nt":
            import ctypes
            import msvcrt
            mode = ctypes.c_uint32()
            h = msvcrt.get_osfhandle(sys.stdin.fileno())
            return bool(ctypes.windll.kernel32.GetConsoleMode(ctypes.c_void_p(h), ctypes.byref(mode)))
        return True
    except Exception:  # noqa: BLE001 - any doubt means "not a human at a console"
        return False


def confirm_bless(n: int) -> bool:
    """P2-1: an agent's Bash/PowerShell call has no console, so it cannot pass this. A human types
    the number of changes being accepted, which forces reading the list printed above."""
    if not _real_console():
        print("bless refuses: it needs an interactive console (agents cannot bless). Run it yourself in a terminal.",
              file=sys.stderr)
        return False
    try:
        typed = input("Type the number of changes you are accepting (%d) to bless: " % n).strip()
    except EOFError:
        return False
    if typed != str(n):
        print("bless aborted: expected %d, got %r" % (n, clean(typed, 20)), file=sys.stderr)
        return False
    return True


def cmd_bless(args) -> int:
    note = (args.note or "").strip()
    if not note:
        print("bless refuses without --note: say what you reviewed and why it's safe.", file=sys.stderr)
        return 3
    prior = None
    try:
        prior, _ = load_baseline(args.baseline)
    except NoBaseline:
        pass
    snap = snapshot(args.root)
    if prior:
        rep = compare(prior, snap)
        n = len(rep.findings)
        print("Blessing over the previous baseline. Changes being accepted:")
        print(render(rep, rep.code(), prior, 0.0))
    else:
        n = len(snap["files"])
        print("First bless: %d watched files become trusted as they are on disk now." % n)
    bad = [r for r, rec in snap["files"].items() if "parse_error" in rec or rec["kind"] == "unreadable"]
    for r in bad:
        print("warning: %s does not parse or cannot be read; blessed by hash only" % r, file=sys.stderr)
    if not confirm_bless(n):
        return 3
    doc = {
        "schema": SCHEMA_VERSION,
        "tool": SCRIPT_REL,
        "blessed_at": now_iso(),
        "blessed_by": args.by or os.environ.get("USERNAME") or os.environ.get("USER") or "unknown",
        "note": note,
        "watch": WATCH,
    }
    doc.update(to_baseline(snap))
    raw = (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")
    atomic_write(args.baseline, raw)
    atomic_write(args.pin, (sha256_bytes(raw) + "\n").encode())
    print("blessed %d files (%d absent) -> %s ; pin -> %s" % (len(snap["files"]), len(snap["absent"]), args.baseline, args.pin))
    return 0


class GateFailure(Exception):
    """The scan could not produce a verdict (timeout, crash, no baseline)."""


def fail_code(args) -> int:
    """P1-1: once a baseline OR the pin exists, any failure holds the commit (2). Exit 3 (open)
    only in the first-run state. A deleted baseline with a live pin is tamper, not first run."""
    return 2 if (os.path.exists(args.baseline) or os.path.exists(args.pin)) else 3


def cmd_scan(args) -> int:
    """Internal: the child half. Prints one ASCII JSON object; the parent decides the exit code."""
    try:
        code, rep, base = run_check(args)
        out = {"code": code, "findings": rep.findings,
               "baseline": {k: base.get(k) for k in ("blessed_at", "blessed_by", "note", "_sha256")}}
    except NoBaseline as e:
        out = {"error": str(e), "no_baseline": True}
    except Exception as e:  # noqa: BLE001
        out = {"error": "%s: %s" % (type(e).__name__, e)}
    sys.stdout.write(json.dumps(out) + "\n")
    return 0


def run_isolated(args):
    """Run the scan in a child `-I -S` interpreter and kill it at the deadline. A starved GIL in a
    pathological regex cannot block this process, and the child sees no site/.pth/env (P1-1, P1-3)."""
    cmd = [sys.executable, "-I", "-S", os.path.abspath(__file__), "--root", args.root, "--baseline", args.baseline,
           "--pin", args.pin, "--alerts", args.alerts, "_scan"]
    try:
        p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=args.deadline)
    except subprocess.TimeoutExpired:  # subprocess.run kills the child before raising
        raise GateFailure("scan exceeded the %.1fs deadline (child killed)" % args.deadline)
    try:
        out = json.loads(p.stdout.decode("ascii"))
    except (ValueError, UnicodeDecodeError):
        raise GateFailure("scan child exited %s without a verdict: %s"
                          % (p.returncode, clean(p.stderr.decode("utf-8", "replace"), 160)))
    if "error" in out:
        raise GateFailure(out["error"])
    rep = Report()
    rep.findings = out["findings"]
    return out["code"], rep, out["baseline"]


def cmd_check(args, t0) -> int:
    import time
    code, rep, base = run_isolated(args)
    el = time.perf_counter() - t0
    if args.json:
        print(json.dumps({"exit": code, "elapsed_s": round(el, 3), "baseline": {k: base.get(k) for k in ("blessed_at", "blessed_by", "note")},
                          "findings": rep.findings}, indent=2))
    else:
        print(render(rep, code, base, el))
    return code


def _show_path(path: str, root: str) -> str:
    rel = os.path.relpath(path, root) if os.path.splitdrive(path)[0].lower() == os.path.splitdrive(root)[0].lower() else path
    return path if rel.startswith("..") else rel.replace("\\", "/")


def bless_announcement(args, base: dict) -> str | None:
    """P2-1: say once, after any bless, who blessed and why, so a bless Kenneth didn't run shows up.
    Keyed on the baseline's sha256 (what the pin holds), not on blessed_at/blessed_by, which a
    forger chooses (R2-P3): ANY baseline swap is announced. The 'seen' stamp lives beside the pin."""
    stamp = args.pin + ".seen"
    cur = str(base.get("_sha256") or "unknown-%s" % now_iso())
    try:
        with open(stamp, "r", encoding="utf-8") as fh:
            if fh.read().strip() == cur:
                return None
    except OSError:
        pass
    try:
        atomic_write(stamp, (cur + "\n").encode("utf-8"))
    except OSError:
        pass
    return "config-integrity: baseline re-blessed at %s by %s: \"%s\". If you did not run this, investigate." % (
        clean(base.get("blessed_at"), 40), clean(base.get("blessed_by"), 40), clean(base.get("note"), 120))


def cmd_gate(args, t0) -> int:
    """Stop-hook mode. stdout carries ONLY the optional hook JSON; the human report goes to stderr."""
    import time
    code, rep, base = run_isolated(args)
    el = time.perf_counter() - t0
    note = bless_announcement(args, base)
    if note:
        print(note, file=sys.stderr)
    if code == 0:
        if note and args.hook_json:
            print(json.dumps({"systemMessage": note}))
        return 0
    print(render(rep, code, base, el), file=sys.stderr)
    if code == 2:
        try:
            append_alert(args.alerts, rep)
        except OSError as e:
            print("config-integrity: could not write alerts log: %s" % clean(e), file=sys.stderr)
        msg = ("CONFIG INTEGRITY ALARM: %d high-risk change(s) in agent/IDE config. Auto-commit SKIPPED. "
               "Review: python %s check ; accept (in your own terminal): python %s bless --note \"...\" ; log: %s"
               % (len(rep.high), SCRIPT_REL, SCRIPT_REL, _show_path(args.alerts, args.root)))
        print(msg, file=sys.stderr)
        if args.hook_json:
            print(json.dumps({"systemMessage": (note + " | " + msg) if note else msg}))
    elif note and args.hook_json:
        print(json.dumps({"systemMessage": note}))
    return code


def build_parser():
    ap = argparse.ArgumentParser(prog="config_integrity", description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=None, help="repo root (default: two levels above this script)")
    ap.add_argument("--baseline", default=None, help="baseline JSON (default: os/forge/integrity/baseline.json)")
    ap.add_argument("--pin", default=None, help="out-of-repo baseline pin (default: %%LOCALAPPDATA%%/jarvis/config-integrity.pin)")
    ap.add_argument("--alerts", default=None, help="alerts log (default: os/forge/integrity/alerts.log)")
    ap.add_argument("--deadline", type=float, default=DEFAULT_DEADLINE, help="hard time budget in seconds for check/gate")
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("bless", help="write the baseline from the current tree (Kenneth only, after review)")
    b.add_argument("--note", required=True, help="what was reviewed and why it's safe")
    b.add_argument("--by", default=None)
    c = sub.add_parser("check", help="diff the watched set against the baseline")
    c.add_argument("--json", action="store_true")
    g = sub.add_parser("gate", help="Stop-hook mode: exit 2 means do NOT commit")
    g.add_argument("--hook-json", action="store_true", help="emit {\"systemMessage\": ...} on stdout for Claude Code")
    sub.add_parser("_scan", help=argparse.SUPPRESS)  # internal: the isolated child of check/gate
    return ap


def main(argv=None) -> int:
    import time
    t0 = time.perf_counter()
    args = None
    try:
        args = build_parser().parse_args(argv)
        args.root = os.path.abspath(args.root or repo_root())
        args.baseline = os.path.abspath(args.baseline or os.path.join(args.root, "os", "forge", "integrity", "baseline.json"))
        args.pin = os.path.abspath(args.pin or default_pin())
        args.alerts = os.path.abspath(args.alerts or os.path.join(args.root, "os", "forge", "integrity", "alerts.log"))
        if args.cmd == "bless":
            return cmd_bless(args)
        if args.cmd == "_scan":
            return cmd_scan(args)
        return cmd_check(args, t0) if args.cmd == "check" else cmd_gate(args, t0)
    except SystemExit as e:  # argparse: a malformed call from the hook is a gate failure, held closed
        return 2 if e.code not in (0, None) else 0
    except Exception as e:  # noqa: BLE001 - GateFailure, or a bug in the parent: never crash the hook
        if args is None or args.cmd == "bless":
            print("config-integrity: ERROR %s: %s" % (type(e).__name__, clean(e)), file=sys.stderr)
            return 3
        code = fail_code(args)
        msg = ("CONFIG INTEGRITY: gate could not reach a verdict (%s) - failing CLOSED, auto-commit SKIPPED. "
               "Run: python %s check" % (clean(e), SCRIPT_REL)) if code == 2 else (
               "config-integrity: %s - no baseline and no pin (first run), failing OPEN (exit 3)" % clean(e))
        print(msg, file=sys.stderr)
        if getattr(args, "hook_json", False):
            print(json.dumps({"systemMessage": msg}))
        return code


if __name__ == "__main__":
    sys.exit(main())
