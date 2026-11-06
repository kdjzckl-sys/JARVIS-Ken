"""jarvis-muse: a read-only MCP server that lets Meta's Muse agent read Kenneth's OWN notes.

STAGED, NOT LIVE. Muse is a third party (Meta). Everything this server returns leaves Anthropic, which
CLAUDE.md section 8 forbids for Class A ("Class A never leaves Anthropic"). So `serve` refuses to start until
the kernel has ratified a decision for it: a file decisions/*muse-mcp*.md carrying a "## Ratification"
section. ANVIL never writes that file. The proposal is os/forge/proposals/2026-11-04-muse-mcp-class-a-egress.md.

Design (one choke point, fail closed):
  - Transport: MCP Streamable HTTP, JSON responses only, stateless. POST only. Bound to 127.0.0.1, fixed in code.
    Muse runs on Meta's cloud, so going live needs a public HTTPS tunnel in front: that step is Kenneth's, after
    the ratification and ultron's audit (README.md).
  - Auth: a bearer token kept OUTSIDE the repo (%LOCALAPPDATA%/jarvis/muse-mcp/token), compared in constant time.
  - Scope: scope.json lists what Muse may read (default: compass, daily and weekly notes, wiki concepts).
    DENY below is hard-coded, so editing scope.json can never reach prospect/client/contact data, agent state,
    secrets or runtime files. A scope root that hits DENY makes the server refuse to start.
  - Every response passes the egress filter: credential-shaped content BLOCKS the whole response (rules mirrored
    from bin/revolver/lib/guard.mjs); third parties' emails/phones/addresses/cards/SSNs and host paths are REDACTED,
    and so are the NAMES of filed contacts, prospects and firms (bin/revolver/lib/denylist.mjs, loaded via node at
    start and refreshed every 5 min). No denylist = `serve` refuses. Unfiled names in free text still pass: residual.
  - Kill switch: the file <state>/KILL turns every request into 503 at once (`server.py kill`).
  - Audit: one JSONL line per request in <state>/audit.jsonl (outside the repo): tool, args, bytes, sha256,
    redaction counts, blocked rule ids. Never the response text.
  - Caps: 64 KB request body, 48 KB tool text, 30 calls/min, 2,000 files walked per search.

Commands (py -3 -I os/forge/muse-mcp/server.py <cmd>):
  check        print the gate status, scope and deny validation. No network.
  init-token   create the token file if missing (prints its PATH, never the token)
  serve        start on 127.0.0.1:<MUSE_MCP_PORT or 3391>. Refuses (exit 3) without ratification or token.
  kill|unkill  create or remove the kill switch
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import hmac
import json
import os
import re
import secrets
import sys
import threading
import time
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SERVER_NAME = "jarvis-muse"
SERVER_VERSION = "0.1.0"
HOST = "127.0.0.1"  # fixed: never bind a public interface; a tunnel fronts this
DEFAULT_PORT = 3391
PROTOCOL_VERSIONS = ("2025-06-18", "2025-03-26", "2024-11-05")
MAX_BODY = 64 * 1024
MAX_TEXT = 48 * 1024
MAX_FILE = 200 * 1024
MAX_WALK = 2000
RATE_PER_MIN = 30
# Public-endpoint hardening (decision 2026-11-06 condition 2; ultron: slowloris could take the box's
# sessions down, not just the bridge). Per-socket-operation timeout, a hard cap on live connections,
# and a cap on audit lines that an UNAUTHENTICATED caller can make us write.
SOCKET_TIMEOUT_S = 10
MAX_CONNS = 8
PREAUTH_AUDIT_PER_MIN = 10

HERE = Path(__file__).resolve().parent
CODE_ROOT = HERE.parents[2]
REPO_ROOT = Path(os.environ.get("MUSE_MCP_ROOT") or CODE_ROOT).resolve()
# Other people's NAMES come from the revolver's own denylist builder (Ultron 2026-08-17 P1-1), loaded through
# node rather than re-implemented here, so the two lists can't drift.
DENYLIST_MJS = Path(os.environ.get("MUSE_MCP_DENYLIST_MJS") or CODE_ROOT / "bin" / "revolver" / "lib" / "denylist.mjs")
TERMS_REFRESH_S = 300


def state_dir() -> Path:
    override = os.environ.get("MUSE_MCP_STATE")
    if override:
        return Path(override)
    base = os.environ.get("LOCALAPPDATA") or str(Path.home() / ".local" / "share")
    return Path(base) / "jarvis" / "muse-mcp"


# ── Hard deny list (code, not config) ─────────────────────────────────────────
# Kenneth's own notes may go; other people's data never does. Matched on the lowercased repo-relative path.
DENY_PREFIXES = (
    "areas/",                 # agent state: prospects, pipeline, CRM, contacts
    "os/",                    # every OS's working files, incl. client and recruiting pipelines
    "bin/", "runtime/", "inbox/", "queue/", "memory/", "routing/", "board/",
    ".claude/", ".git/", "node_modules/",
    "jarvis/wiki/raw/",       # clippings and agent briefs (prospect data lives there)
    "jarvis/wiki/pages/people/",
)
DENY_NAME_PARTS = ("contact", "deal", "crm", "lead", "prospect", "client", "secret", "token",
                   "credential", "password", ".env", "apikey", "api-key", "api_key")


def denied(rel: str) -> str | None:
    """Return the reason a repo-relative path is denied, or None."""
    p = rel.replace("\\", "/").lstrip("/").lower()
    for pre in DENY_PREFIXES:
        if p == pre.rstrip("/") or p.startswith(pre):
            return f"deny prefix {pre}"
    name = p.rsplit("/", 1)[-1]
    for part in DENY_NAME_PARTS:
        if part in name:
            return f"deny name part '{part}'"
    return None


# ── Egress filter ─────────────────────────────────────────────────────────────
# BLOCK rules mirror bin/revolver/lib/guard.mjs secret.* (credentials: always fatal).
BLOCK_RULES = [
    ("secret.anthropic", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{10,}")),
    ("secret.openai", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{20,}")),
    ("secret.google", re.compile(r"\bAIza[A-Za-z0-9_-]{30,}")),
    ("secret.github", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("secret.slack", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("secret.aws", re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b")),
    ("secret.jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("secret.pem", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("secret.conn", re.compile(r"\b(?:postgres|postgresql|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:@/]+:[^\s@/]+@", re.I)),
    ("secret.envassign", re.compile(r"\b[A-Z0-9_]{3,}(?:_API_KEY|_TOKEN|_SECRET|_PASSWORD|SERVICE_ROLE[A-Z_]*)\s*=\s*\S{8,}")),
    ("secret.bearer", re.compile(r"\bauthorization\s*:\s*bearer\s+\S{16,}", re.I)),
]
# REDACT rules: other people's contact data and host paths. Over-redaction is the safe direction.
# secret.entropy is REDACT here, not BLOCK (deviation from the revolver): Kenneth's notes are full of commit
# SHAs and ids, and blocking on them would block most files. ultron should rule on this.
REDACT_RULES = [
    ("pii.email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("pii.ssn", re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("pii.card", re.compile(r"\b(?:\d[ -]?){13,19}\b")),
    ("pii.phone.intl", re.compile(r"\+(?:[2-9]\d{0,2})[\s.-]?\d[\d\s.-]{7,14}\d")),
    ("pii.phone.nanp", re.compile(r"(?:\+?1[\s.-]?)?\(?\b[2-9]\d{2}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b")),
    ("pii.address", re.compile(r"\b\d{1,6}\s+[A-Z][A-Za-z.'-]+(?:\s+[A-Z][A-Za-z.'-]+)*\s+(?:St|Street|Ave|Avenue|Rd|Road|Blvd|Dr|Drive|Ln|Lane|Way|Ct|Court|Pl|Place|Pkwy|Hwy)\b\.?")),
    ("host.winpath", re.compile(r"[A-Za-z]:\\+Users\\+[A-Za-z0-9._-]+")),
    ("host.unixhome", re.compile(r"/(?:home|Users)/[A-Za-z0-9._-]+")),
    ("host.localappdata", re.compile(r"%LOCALAPPDATA%|%USERPROFILE%", re.I)),
    ("secret.entropy", re.compile(r"\b[A-Za-z0-9_-]{32,}\b")),
]


_NODE_LOADER = (
    "import {pathToFileURL} from 'node:url';"
    "const m = await import(pathToFileURL(process.env.DL_MJS).href);"
    "const r = m.buildIdentityTerms({repoRoot: process.env.DL_ROOT});"
    "process.stdout.write(JSON.stringify({terms: r.terms, problems: r.problems}));"
)


def build_identity_terms(root: Path = REPO_ROOT) -> tuple[list[str], list[str]]:
    """(terms, problems) from bin/revolver/lib/denylist.mjs. Raises RuntimeError if node or the module fails."""
    import subprocess
    env = dict(os.environ, DL_MJS=str(DENYLIST_MJS), DL_ROOT=str(root))
    try:
        r = subprocess.run(["node", "--input-type=module", "-e", _NODE_LOADER], env=env,
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise RuntimeError(f"node failed: {e}") from e
    if r.returncode != 0:
        raise RuntimeError(f"denylist loader exit {r.returncode}: {r.stderr.strip()[:300]}")
    data = json.loads(r.stdout)
    return [t for t in data.get("terms", []) if isinstance(t, str) and t.strip()], list(data.get("problems", []))


def compile_terms(terms: list[str]):
    """One case-insensitive alternation, longest term first, word-bounded. None when the list is empty."""
    uniq = sorted({t.strip() for t in terms if t and t.strip()}, key=len, reverse=True)
    if not uniq:
        return None
    return re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(re.escape(t) for t in uniq) + r")(?![A-Za-z0-9])", re.I)


def egress_filter(text: str, ident_rx=None) -> tuple[str | None, list[str], dict[str, int]]:
    """Return (filtered text or None when blocked, blocked rule ids, redaction counts)."""
    hits = [rid for rid, rx in BLOCK_RULES if rx.search(text)]
    if hits:
        return None, hits, {}
    counts: dict[str, int] = {}
    if ident_rx is not None:
        text, n = ident_rx.subn("[REDACTED:identity.term]", text)
        if n:
            counts["identity.term"] = n
    for rid, rx in REDACT_RULES:
        text, n = rx.subn(f"[REDACTED:{rid}]", text)
        if n:
            counts[rid] = n
    return text, [], counts


# ── Scope ─────────────────────────────────────────────────────────────────────
class ScopeError(Exception):
    pass


def load_scope(root: Path = REPO_ROOT, scope_file: Path | None = None) -> list[str]:
    """Load scope.json and refuse any root the deny list covers. Returns posix repo-relative roots."""
    sf = scope_file or Path(os.environ.get("MUSE_MCP_SCOPE") or HERE / "scope.json")
    data = json.loads(sf.read_text(encoding="utf-8"))
    roots = data.get("read", [])
    if not isinstance(roots, list) or not roots:
        raise ScopeError("scope.json 'read' must be a non-empty list")
    out = []
    for r in roots:
        rel = str(r).replace("\\", "/").strip().lstrip("/")
        if not rel or ".." in rel.split("/"):
            raise ScopeError(f"bad scope root: {r!r}")
        why = denied(rel)
        if why:
            raise ScopeError(f"scope root {rel!r} is denied ({why})")
        out.append(rel.rstrip("/"))
    return out


def in_scope(rel: str, scope: list[str]) -> bool:
    for s in scope:
        if rel == s or rel.startswith(s + "/"):
            return True
    return False


def resolve_note(rel_in: str, scope: list[str], root: Path = REPO_ROOT) -> tuple[Path | None, str]:
    """Resolve a requested path. Returns (absolute path, "") or (None, reason). Fails closed."""
    rel = str(rel_in).replace("\\", "/").strip().lstrip("/")
    if not rel or ".." in rel.split("/") or ":" in rel:
        return None, "invalid path"
    if not rel.lower().endswith(".md"):
        return None, "only .md files"
    why = denied(rel)
    if why:
        return None, f"denied ({why})"
    if not in_scope(rel, scope):
        return None, "outside scope"
    try:
        real = (root / rel).resolve(strict=True)
        real_rel = real.relative_to(root).as_posix()
    except (OSError, ValueError):
        return None, "not found"
    # A link or junction can point elsewhere: re-check the REAL path against deny and scope.
    if denied(real_rel) or not in_scope(real_rel, scope):
        return None, "resolves outside scope"
    if not real.is_file():
        return None, "not a file"
    return real, ""


def iter_scope_files(scope: list[str], root: Path = REPO_ROOT):
    n = 0
    for s in scope:
        base = root / s
        if base.is_file() and s.lower().endswith(".md"):
            n += 1
            yield s, base
            continue
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
            for fn in sorted(filenames):
                if not fn.lower().endswith(".md") or fn.startswith("."):
                    continue
                p = Path(dirpath) / fn
                try:
                    rel = p.resolve().relative_to(root).as_posix()
                except (OSError, ValueError):
                    continue
                if denied(rel) or not in_scope(rel, scope):
                    continue
                n += 1
                if n > MAX_WALK:
                    return
                yield rel, p


# ── Tools ─────────────────────────────────────────────────────────────────────
def today_et() -> str:
    try:
        from zoneinfo import ZoneInfo
        return _dt.datetime.now(ZoneInfo("America/New_York")).date().isoformat()
    except Exception:
        return _dt.date.today().isoformat()  # this box runs on ET


TOOLS = [
    {"name": "read_compass", "description": "Read Kenneth's compass.md: his quarterly bet, goals and non-negotiables.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False}},
    {"name": "read_daily_note", "description": "Read Kenneth's daily note for a date (YYYY-MM-DD, default today, US Eastern).",
     "inputSchema": {"type": "object", "properties": {"date": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"}},
                     "additionalProperties": False}},
    {"name": "list_notes", "description": "List the notes Muse may read under one scope folder (newest name first).",
     "inputSchema": {"type": "object", "properties": {"folder": {"type": "string"},
                                                       "limit": {"type": "integer", "minimum": 1, "maximum": 50}},
                     "required": ["folder"], "additionalProperties": False}},
    {"name": "read_note", "description": "Read one in-scope markdown note by repo-relative path.",
     "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"],
                     "additionalProperties": False}},
    {"name": "search_notes", "description": "Case-insensitive keyword search across in-scope notes. Returns path, line and snippet.",
     "inputSchema": {"type": "object", "properties": {"query": {"type": "string", "minLength": 2, "maxLength": 200},
                                                       "limit": {"type": "integer", "minimum": 1, "maximum": 20}},
                     "required": ["query"], "additionalProperties": False}},
]
TOOL_NAMES = {t["name"] for t in TOOLS}


def _read_capped(p: Path) -> str:
    if p.stat().st_size > MAX_FILE:
        return p.read_bytes()[:MAX_FILE].decode("utf-8", errors="replace") + "\n[truncated: file over 200 KB]"
    return p.read_text(encoding="utf-8", errors="replace")


NO_RESULTS = "No results."


def run_tool(name: str, args: dict, scope: list[str], root: Path = REPO_ROOT,
             ident_rx=None, meta: dict | None = None) -> tuple[str, bool]:
    """Return (raw text, is_error). Raw text still has to pass egress_filter.

    ident_rx is the identity-term regex. search_notes needs it: it matches the query against
    the FILTERED line, never the raw one (ultron 2026-11-06). meta, when given, collects
    local-only counters for the audit line.
    """
    if not isinstance(args, dict):
        return "arguments must be an object", True
    if name == "read_compass":
        p, why = resolve_note("compass.md", scope, root)
        return (_read_capped(p), False) if p else (f"compass unavailable: {why}", True)
    if name == "read_daily_note":
        date = args.get("date") or today_et()
        if not isinstance(date, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            return "date must be YYYY-MM-DD", True
        p, why = resolve_note(f"journal/daily/{date}.md", scope, root)
        return (_read_capped(p), False) if p else (f"no daily note for {date}: {why}", True)
    if name == "read_note":
        p, why = resolve_note(str(args.get("path", "")), scope, root)
        return (_read_capped(p), False) if p else (f"cannot read: {why}", True)
    if name == "list_notes":
        folder = str(args.get("folder", "")).replace("\\", "/").strip().strip("/")
        limit = args.get("limit", 20)
        if not isinstance(limit, int) or not 1 <= limit <= 50:
            return "limit must be 1-50", True
        if not folder or ".." in folder.split("/") or denied(folder) or not in_scope(folder, scope):
            return "folder is outside scope", True
        names = sorted((rel for rel, _ in iter_scope_files([folder], root)), reverse=True)[:limit]
        return ("\n".join(names) if names else "(no notes)"), False
    if name == "search_notes":
        q = args.get("query")
        limit = args.get("limit", 5)
        if not isinstance(q, str) or not 2 <= len(q.strip()) <= 200:
            return "query must be 2-200 characters", True
        if not isinstance(limit, int) or not 1 <= limit <= 20:
            return "limit must be 1-20", True
        # Match the query against what Muse would be SHOWN, never the raw line. Matching raw text
        # made search an oracle: a redacted phone, email or name could be rebuilt one character
        # at a time from hit/no-hit answers, and a credential's prefix from "blocked" vs "No
        # results." (ultron, decision 2026-11-06 condition 2). A line holding a credential is
        # skipped outright, so it answers exactly like a line that isn't there.
        ql = q.strip().lower()
        hits = []
        skipped = 0
        for rel, p in iter_scope_files(scope, root):
            try:
                if p.stat().st_size > MAX_FILE:
                    continue
                for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    shown, _blocked, _counts = egress_filter(line, ident_rx)
                    if shown is None:
                        skipped += 1
                        continue
                    if ql in shown.lower():
                        hits.append(f"{rel}:{i}: {shown.strip()[:300]}")
                        break
            except OSError:
                continue
            if len(hits) >= limit:
                break
        if meta is not None and skipped:
            meta["credential_lines_skipped"] = skipped
        return ("\n".join(hits) if hits else NO_RESULTS), False
    return f"unknown tool: {name}", True


# ── Gates ─────────────────────────────────────────────────────────────────────
def ratification(root: Path = REPO_ROOT) -> str | None:
    """Path of a ratified decisions/*muse-mcp*.md, or None. Only the kernel writes decisions/."""
    d = root / "decisions"
    if not d.is_dir():
        return None
    for f in sorted(d.glob("*muse-mcp*.md")):
        try:
            if re.search(r"^## Ratification\b", f.read_text(encoding="utf-8", errors="replace"), re.M):
                return f.relative_to(root).as_posix()
        except OSError:
            continue
    return None


def read_token() -> str | None:
    tf = state_dir() / "token"
    try:
        t = tf.read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return t if len(t) >= 32 else None


def killed() -> bool:
    return (state_dir() / "KILL").exists()


def audit(entry: dict) -> None:
    try:
        sd = state_dir()
        sd.mkdir(parents=True, exist_ok=True)
        entry = {"ts": _dt.datetime.now().isoformat(timespec="seconds"), **entry}
        with open(sd / "audit.jsonl", "a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=True) + "\n")
    except OSError:
        pass  # an audit write failure must not open a hole; the request already passed every gate


# ── HTTP / JSON-RPC ───────────────────────────────────────────────────────────
class Gateway:
    def __init__(self, token: str, scope: list[str], root: Path = REPO_ROOT,
                 allowed_origins: tuple[str, ...] = (), rate: int = RATE_PER_MIN, ident_rx=None):
        self.token = token
        self.scope = scope
        self.root = root
        self.allowed_origins = allowed_origins
        self.rate = rate
        self.ident_rx = ident_rx  # swapped whole by the refresher; a stale list beats no list
        self._calls: deque[float] = deque()
        self._lock = threading.Lock()
        self.preauth_audit_rate = PREAUTH_AUDIT_PER_MIN
        self._pre_calls: deque[float] = deque()
        self._pre_suppressed = 0

    def preauth_audit(self, entry: dict) -> bool:
        """Audit a request refused BEFORE auth (401/403/503/conn cap), at most N lines a minute.

        Anyone who can reach the URL can trigger these, so unbounded writes would let them fill
        the disk (ultron 2026-11-06). Lines over the cap are counted, not lost: the next line
        written carries `suppressed_since_last`.
        """
        now = time.monotonic()
        with self._lock:
            while self._pre_calls and now - self._pre_calls[0] > 60:
                self._pre_calls.popleft()
            if len(self._pre_calls) >= self.preauth_audit_rate:
                self._pre_suppressed += 1
                return False
            self._pre_calls.append(now)
            sup, self._pre_suppressed = self._pre_suppressed, 0
        audit({**entry, "suppressed_since_last": sup} if sup else entry)
        return True

    def rate_ok(self) -> bool:
        now = time.monotonic()
        with self._lock:
            while self._calls and now - self._calls[0] > 60:
                self._calls.popleft()
            if len(self._calls) >= self.rate:
                return False
            self._calls.append(now)
            return True

    def handle_rpc(self, msg: dict) -> tuple[dict | None, dict]:
        """Return (JSON-RPC response or None for a notification, audit fields)."""
        mid = msg.get("id")
        method = msg.get("method")
        info: dict = {"method": method}
        if "id" not in msg:
            return None, info  # notification: 202, no body
        if method == "initialize":
            want = (msg.get("params") or {}).get("protocolVersion")
            ver = want if want in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0]
            return {"jsonrpc": "2.0", "id": mid, "result": {
                "protocolVersion": ver,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                "instructions": "Read-only access to Kenneth's own notes. Other people's contact details are redacted.",
            }}, info
        if method == "ping":
            return {"jsonrpc": "2.0", "id": mid, "result": {}}, info
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}, info
        if method == "tools/call":
            params = msg.get("params") or {}
            name = params.get("name")
            args = params.get("arguments") or {}
            info.update(tool=name, args=args if isinstance(args, dict) else str(args)[:200])
            if name not in TOOL_NAMES:
                return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": f"unknown tool: {name}"}}, info
            meta: dict = {}
            raw, is_err = run_tool(name, args, self.scope, self.root, self.ident_rx, meta)
            info.update(meta)
            out, blocked, counts = egress_filter(raw, self.ident_rx)
            if out is None:
                info.update(blocked=blocked)
                if name == "search_notes":
                    # Belt and braces: search must never answer differently because a credential
                    # exists. run_tool already skips such lines; this holds if that ever regresses.
                    out, is_err = NO_RESULTS, False
                else:
                    out, is_err = f"blocked by the egress filter (credential-shaped content: {', '.join(blocked)})", True
            if len(out.encode("utf-8")) > MAX_TEXT:
                out = out.encode("utf-8")[:MAX_TEXT].decode("utf-8", errors="ignore") + "\n[truncated at 48 KB]"
            info.update(bytes=len(out.encode("utf-8")), sha256=hashlib.sha256(out.encode("utf-8")).hexdigest(),
                        redacted=counts, is_error=is_err)
            return {"jsonrpc": "2.0", "id": mid, "result": {"content": [{"type": "text", "text": out}],
                                                            "isError": is_err}}, info
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "method not found"}}, info


def make_handler(gw: Gateway):
    class Handler(BaseHTTPRequestHandler):
        server_version = f"{SERVER_NAME}/{SERVER_VERSION}"
        sys_version = ""
        timeout = SOCKET_TIMEOUT_S  # StreamRequestHandler applies it to every recv/send on the socket

        def log_message(self, *a):  # no request lines to stderr; the audit log is the record
            pass

        def _send(self, code: int, body: dict | None = None, extra: dict | None = None):
            data = b"" if body is None else json.dumps(body).encode("utf-8")
            self.send_response(code)
            if body is not None:
                self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            for k, v in (extra or {}).items():
                self.send_header(k, v)
            self.end_headers()
            if data:
                self.wfile.write(data)

        def _gate(self) -> bool:
            if killed():
                gw.preauth_audit({"status": 503, "why": "kill switch"})
                self._send(503, {"error": "disabled"})
                return False
            origin = self.headers.get("Origin")
            if origin and origin not in gw.allowed_origins:
                gw.preauth_audit({"status": 403, "why": "origin", "origin": origin[:100]})
                self._send(403, {"error": "origin not allowed"})
                return False
            auth = self.headers.get("Authorization", "")
            ok = auth.startswith("Bearer ") and hmac.compare_digest(auth[7:].encode(), gw.token.encode())
            if not ok:
                gw.preauth_audit({"status": 401, "why": "auth"})
                self._send(401, {"error": "unauthorized"}, {"WWW-Authenticate": "Bearer"})
                return False
            return True

        def do_GET(self):
            if self._gate():
                self._send(405, {"error": "POST only"}, {"Allow": "POST"})

        do_DELETE = do_GET
        do_PUT = do_GET

        def do_POST(self):
            if not self._gate():
                return
            if not gw.rate_ok():
                audit({"status": 429, "why": "rate"})
                self._send(429, {"error": "rate limit"}, {"Retry-After": "60"})
                return
            length = self.headers.get("Content-Length")
            if length is None or not length.isdigit():
                self._send(411, {"error": "Content-Length required"})
                return
            if int(length) > MAX_BODY:
                audit({"status": 413, "why": "body", "len": int(length)})
                self._send(413, {"error": "body too large"})
                return
            try:
                msg = json.loads(self.rfile.read(int(length)).decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "parse error"}})
                return
            if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0":
                self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "single JSON-RPC 2.0 object only"}})
                return
            resp, info = gw.handle_rpc(msg)
            audit({"status": 202 if resp is None else 200, **info})
            if resp is None:
                self._send(202)
            else:
                self._send(200, resp)

    return Handler


class CappedServer(ThreadingHTTPServer):
    """ThreadingHTTPServer with a hard cap on live connections.

    A connection over the cap is closed at accept, before a thread exists for it, so a flood of
    slow clients costs at most MAX_CONNS threads (each bounded by the socket timeout).
    """
    daemon_threads = True

    def __init__(self, addr, handler, gw: Gateway, max_conns: int = MAX_CONNS):
        super().__init__(addr, handler)
        self.gw = gw
        self._slots = threading.BoundedSemaphore(max_conns)

    def process_request(self, request, client_address):
        if not self._slots.acquire(blocking=False):
            self.gw.preauth_audit({"status": 0, "why": "connection cap"})
            self.shutdown_request(request)
            return
        try:
            super().process_request(request, client_address)
        except Exception:
            self._slots.release()
            raise

    def process_request_thread(self, request, client_address):
        try:
            super().process_request_thread(request, client_address)
        finally:
            self._slots.release()

    def handle_error(self, request, client_address):
        # socketserver prints a full traceback to stderr for every aborted connection, which an
        # anonymous caller can trigger at will. Record the error type through the capped audit.
        self.gw.preauth_audit({"status": 0, "why": "connection error", "err": type(sys.exc_info()[1]).__name__})


def build_server(gw: Gateway, port: int, max_conns: int = MAX_CONNS) -> ThreadingHTTPServer:
    return CappedServer((HOST, port), make_handler(gw), gw, max_conns)


# ── CLI ───────────────────────────────────────────────────────────────────────
def _origins() -> tuple[str, ...]:
    raw = os.environ.get("MUSE_MCP_ALLOWED_ORIGINS", "")
    return tuple(o.strip() for o in raw.split(",") if o.strip())


def cmd_check() -> int:
    print(f"repo root : {REPO_ROOT}")
    print(f"state dir : {state_dir()}")
    try:
        scope = load_scope()
        print(f"scope     : {', '.join(scope)}  (deny list validated)")
    except (ScopeError, OSError, ValueError) as e:
        print(f"scope     : REFUSED ({e})")
        scope = None
    try:
        terms, problems = build_identity_terms()
        print(f"names     : {len(terms)} identity terms from {DENYLIST_MJS.name} (redacted on egress; never printed)")
        for p in problems:
            print(f"names     : problem: {p}")
    except RuntimeError as e:
        terms = []
        print(f"names     : REFUSED ({e})")
    rat = ratification()
    print(f"ratified  : {rat or 'NO (needs decisions/*muse-mcp*.md with ## Ratification; the kernel writes it)'}")
    print(f"token     : {'present' if read_token() else 'missing (run init-token)'}")
    print(f"kill      : {'ON (every request 503)' if killed() else 'off'}")
    ready = bool(scope and terms and rat and read_token() and not killed())
    print(f"serve     : {'would start' if ready else 'would REFUSE'}")
    return 0


def cmd_init_token() -> int:
    tf = state_dir() / "token"
    if read_token():
        print(f"token exists: {tf}")
        return 0
    tf.parent.mkdir(parents=True, exist_ok=True)
    tf.write_text(secrets.token_urlsafe(32), encoding="utf-8")
    print(f"token written: {tf}  (paste it into Muse's connector settings; never commit it)")
    return 0


def cmd_serve() -> int:
    rat = ratification()
    if not rat:
        print("REFUSED: no ratified decisions/*muse-mcp*.md. Class A leaves Anthropic only on a kernel decision.", file=sys.stderr)
        return 3
    token = read_token()
    if not token:
        print("REFUSED: no token (run init-token).", file=sys.stderr)
        return 3
    try:
        scope = load_scope()
    except (ScopeError, OSError, ValueError) as e:
        print(f"REFUSED: scope ({e}).", file=sys.stderr)
        return 3
    try:
        terms, problems = build_identity_terms()
    except RuntimeError as e:
        print(f"REFUSED: identity denylist ({e}). No name filter, no egress.", file=sys.stderr)
        return 3
    ident_rx = compile_terms(terms)
    if ident_rx is None:
        print("REFUSED: identity denylist is empty. No name filter, no egress.", file=sys.stderr)
        return 3
    port = int(os.environ.get("MUSE_MCP_PORT", DEFAULT_PORT))
    gw = Gateway(token, scope, allowed_origins=_origins(), ident_rx=ident_rx)
    srv = build_server(gw, port)

    def refresh():
        while True:
            time.sleep(TERMS_REFRESH_S)
            try:
                t, pr = build_identity_terms()
                rx = compile_terms(t)
                if rx is not None:
                    gw.ident_rx = rx
                audit({"event": "terms-refresh", "terms": len(t), "problems": len(pr)})
            except RuntimeError as e:
                audit({"event": "terms-refresh-failed", "why": str(e)[:200]})  # keep the last good list

    threading.Thread(target=refresh, daemon=True).start()
    audit({"event": "start", "port": port, "ratified_by": rat, "scope": scope, "terms": len(terms),
           "term_problems": len(problems)})
    print(f"{SERVER_NAME} on http://{HOST}:{port}/  scope={scope}  ratified={rat}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        audit({"event": "stop"})
    return 0


def cmd_kill(on: bool) -> int:
    k = state_dir() / "KILL"
    if on:
        k.parent.mkdir(parents=True, exist_ok=True)
        k.write_text(_dt.datetime.now().isoformat(), encoding="utf-8")
        print(f"kill switch ON: {k}")
    else:
        k.unlink(missing_ok=True)
        print("kill switch off")
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "check":
        return cmd_check()
    if cmd == "init-token":
        return cmd_init_token()
    if cmd == "serve":
        return cmd_serve()
    if cmd in ("kill", "unkill"):
        return cmd_kill(cmd == "kill")
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
