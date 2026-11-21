# -*- coding: utf-8 -*-
"""OUTCRY self-healing loop for the career OS. Class C: no model, no network, nothing outward-facing.

    py -3 os/career/heal/heal.py scan                 # detect only: refresh tickets.json + HEAL.md, change nothing
    py -3 os/career/heal/heal.py run [--dry-run]      # scan, then apply the fixes Kenneth ratified to run on their own
    py -3 os/career/heal/heal.py list [--all]
    py -3 os/career/heal/heal.py show <id>
    py -3 os/career/heal/heal.py approve <id> [<id> ...]      # Kenneth's approval: apply one staged fix
    py -3 os/career/heal/heal.py approve --healer <name>      # ... or every open fix from one healer
    py -3 os/career/heal/heal.py reject <id> [--note "..."]   # never offered again while the problem stays
    py -3 os/career/heal/heal.py policy                       # each healer's mode, and what is actually live
    py -3 os/career/heal/heal.py ratify <healer|recommended> [--mode auto|propose|off] --by "<Kenneth's words>"
    py -3 os/career/heal/heal.py llm-queue | ingest           # the optional model repair tier (heal-agent.ps1)

Every healer watches ONE failure class this OS actually hit (README.md has the history). A healer finds
problems; each problem becomes a ticket with an id that stays stable across runs. Three outcomes:
  - the fix is applied on its own: only when Kenneth has ratified the policy AND set that healer to auto
    AND the healer is on the AUTO_ELIGIBLE list in this file (a policy edit can't widen that list);
  - the fix waits on HEAL.md for `approve <id>`;
  - the ticket is report-only (another OS, the kernel or a person has to act).
A problem that disappears on a later scan closes its ticket as `resolved`, so the board heals too.

Hard walls, enforced in code (apply_fix -> _check_write):
  * writes only inside OUTCRY's write roots, the two resume folders (rebuilds, stale temp files) and this
    loop's own state folder; never os/career/heal/policy.json or this file through a ticket;
  * never a file the S&T sender pins in os/forge/st-autosend/MANIFEST.json, except `restore`, which may
    only put back the exact bytes the manifest hashed;
  * commands only from ALLOWED_CMDS (resume rebuilds, the tracker rebuild, mark_sent, the SHU draft
    re-address script); nothing that sends, posts, submits or opens a browser;
  * every file it touches is backed up first under %LOCALAPPDATA%/jarvis/career-heal/backups/.
"""
import argparse
import ctypes
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO =Path(__file__).resolve().parents[3]
HERE_REL = "os/career/heal"
STATE = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "jarvis" / "career-heal"
AUTOPILOT_STATE = Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "jarvis" / "career-autopilot"
RESUME_DIRS = {
    "standing": Path.home() / "Downloads" / "resume-2026-08",
    "ats": Path.home() / "Downloads" / "Resumes - ATS 11-11",
}
WRITE_ROOTS = ("areas/career/", "areas/network/", "areas/internships/", "areas/school/", "areas/clubs/",
               "areas/unity/", "bin/career/", "bin/network/", "bin/crm/", "bin/resume/", "bin/sheets/",
               "bin/letterlab/", "os/career/")
# A ticket may never rewrite the loop's own safety layer.
SELF_PROTECTED = ("os/career/heal/heal.py", "os/career/heal/policy.json", "os/career/heal/shu_draft_fix.ps1",
                  "os/career/heal/heal-agent.ps1", "os/career/heal/repair-prompt.md")
MANIFEST_REL = "os/forge/st-autosend/MANIFEST.json"

# Healers that may ever run unattended. Everything else is approve-only or report-only, whatever policy says.
AUTO_ELIGIBLE = {"memory-lf", "stale-temp", "tracker-missed", "resume-drift", "packet-facts", "stale-dates",
                 "sent-reconcile", "shu-recipients"}

ALLOWED_CMDS = [
    r"^py -3 bin/resume/fit_one\.py [a-z0-9_]+$",
    r"^py -3 bin/resume/ats_plain\.py [a-z0-9_]+$",
    r"^powershell -NoProfile -ExecutionPolicy Bypass -File bin/career/common-ground-run\.ps1 -Tracker$",
    r"^py -3 bin/network/mark_sent\.py [a-z0-9][a-z0-9-]* --date \d{4}-\d{2}-\d{2} --mailbox outlook( --reengage)?$",
    r"^powershell -NoProfile -ExecutionPolicy Bypass -File os/career/heal/shu_draft_fix\.ps1 -EntryId [0-9A-Fa-f]+"
    r" -Address [^\s@]+@[^\s@]+\.[A-Za-z]{2,}$",
]

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LIVE_ROLE = {"open", "watch", "unverified"}
SENTISH = {"sent", "replied", "active", "dead", "bounced", "booked"}


# ----------------------------------------------------------------------------------------------- basics

def now_s(t=None):
    return (t or dt.datetime.now()).strftime("%Y-%m-%d %H:%M")


def rel(path, repo):
    try:
        return Path(path).resolve().relative_to(Path(repo).resolve()).as_posix()
    except ValueError:
        return str(path)


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tid(healer, key):
    pre = "".join(w[0] for w in healer.split("-"))[:3]
    return "%s-%s" % (pre, hashlib.sha1(("%s|%s" % (healer, key)).encode("utf-8")).hexdigest()[:6])


def free_ram_mb():
    class MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    try:
        m = MS()
        m.dwLength = ctypes.sizeof(MS)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return int(m.ullAvailPhys / 1048576)
    except Exception:
        return -1


def proc_running(image):
    try:
        out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq %s" % image, "/NH"], capture_output=True,
                             text=True, timeout=30).stdout
        return image.lower() in out.lower()
    except Exception:
        return False


def frontmatter(text):
    """Top-level `key: value` pairs of a leading --- block (quotes stripped). Nested keys are skipped."""
    out = {}
    if not text.startswith("---"):
        return out
    end = text.find("\n---", 3)
    if end < 0:
        return out
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            v = m.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            out[m.group(1)] = v
    return out


def read_text(p):
    return Path(p).read_text(encoding="utf-8-sig", errors="replace")


def parse_day(s):
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except Exception:
        return None


# ----------------------------------------------------------------------------------------------- context

class Ctx:
    """Everything a healer reads. Tests build one over a temp folder."""

    def __init__(self, repo=REPO, now=None, state=STATE, resume_dirs=None, autopilot_state=AUTOPILOT_STATE,
                 dry=False, procs=None, ram=None):
        self.repo = Path(repo)
        self.now = now or dt.datetime.now()
        self.today = self.now.date()
        self.state = Path(state)
        self.resume_dirs = dict(RESUME_DIRS) if resume_dirs is None else resume_dirs
        self.autopilot_state = Path(autopilot_state)
        self.dry = dry
        self._procs = procs      # test hook: set of running image names
        self._ram = ram          # test hook: free MB
        self._pinned = None
        self._contacts = None
        self._outbox = None
        self.policy = load_policy(self.repo)

    def p(self, r):
        return self.repo / r

    def running(self, image):
        if self._procs is not None:
            return image.upper() in {x.upper() for x in self._procs}
        return proc_running(image)

    def ram(self):
        return self._ram if self._ram is not None else free_ram_mb()

    @property
    def pinned(self):
        if self._pinned is None:
            try:
                self._pinned = dict(json.loads(read_text(self.p(MANIFEST_REL))).get("files", {}))
            except Exception:
                self._pinned = {}
        return self._pinned

    @property
    def contacts(self):
        """id -> frontmatter of areas/network/contacts/*.md"""
        if self._contacts is None:
            self._contacts = {}
            d = self.p("areas/network/contacts")
            for f in sorted(d.glob("*.md")) if d.exists() else []:
                try:
                    self._contacts[f.stem] = frontmatter(read_text(f))
                except Exception:
                    pass
        return self._contacts

    @property
    def outbox(self):
        """Every drafted message on disk: dicts with id/to/subject/body + _file/_batch_date."""
        if self._outbox is None:
            self._outbox = []
            root = self.p("areas/network/outbox")
            for f in sorted(root.glob("*/*.json")) if root.exists() else []:
                if f.parent.name in ("held", "send-day", "archive", "replies") or "RETIRED" in f.name:
                    continue
                try:
                    data = json.loads(read_text(f))
                except Exception:
                    continue
                m = re.match(r"^(\d{4}-\d{2}-\d{2})", f.parent.name)
                fallback = parse_day(m.group(1)) if m else dt.date.fromtimestamp(f.stat().st_mtime)
                for it in _items(data):
                    if isinstance(it, dict) and it.get("id") and (it.get("body") or it.get("to")):
                        it = dict(it)
                        it["_file"] = rel(f, self.repo)
                        it["_batch_date"] = parse_day(it.get("batch")) or fallback
                        self._outbox.append(it)
        return self._outbox


def _items(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for k in ("drafts", "emails", "items", "messages"):
            if isinstance(data.get(k), list):
                return data[k]
    return []


def F(key, title, kind="report", fix=None, detail="", owner="", auto_ok=True, llm_ok=False):
    """One finding. kind: report | lf | delete | edit_line | replace | cmd | restore | edits"""
    return dict(key=key, title=title, kind=kind, fix=fix, detail=detail, owner=owner, auto_ok=auto_ok,
                llm_ok=llm_ok)


# ----------------------------------------------------------------------------------------------- healers
# Each returns (status, findings). status: "ok" | "skipped: <why>" | "error: <why>".
# "skipped" keeps the healer's open tickets as they are (no resolve on a scan that couldn't look).

def _born_lf(ctx, r):
    """True if the file's first committed version had no CRLF (so CRLF now is a flip, not its native form).
    A file git has never seen counts as LF-born: this OS writes memory LF."""
    try:
        add = _git(ctx, "log", "--diff-filter=A", "--format=%H", "--", r).stdout.decode().split()
        if not add:
            return True
        return b"\r\n" not in _git(ctx, "show", "%s:%s" % (add[-1], r)).stdout
    except Exception:
        return True


def h_memory_lf(ctx):
    """MEMORY files must stay the way they were born (11-20: a Python write_text flipped os/career/MEMORY.md to
    CRLF). Flags a file that has mixed endings, or CRLF now when its first commit was LF. Files that were
    always CRLF are left alone: converting them is churn, not a repair."""
    out = []
    for f in sorted(ctx.p("os/career").rglob("MEMORY*.md")):
        b = f.read_bytes()
        if b"\r\n" not in b:
            continue
        r = rel(f, ctx.repo)
        mixed = b.count(b"\n") != b.count(b"\r\n")
        if mixed or _born_lf(ctx, r):
            out.append(F(r, "%s has %s line endings" % (r, "mixed" if mixed else "CRLF (it was committed LF)"),
                         "lf", {"path": r}))
    return "ok", out


def h_memory_size(ctx):
    """The seat-memory ritual caps the live file at ~150 lines; past that an archive pass is due."""
    f = ctx.p("os/career/MEMORY.md")
    if not f.exists():
        return "ok", []
    n = len(read_text(f).splitlines())
    cap = int(ctx.policy.get("memory_line_cap", 150))
    if n <= cap:
        return "ok", []
    return "ok", [F("os/career/MEMORY.md", "os/career/MEMORY.md is %d lines (cap ~%d): archive pass due" % (n, cap),
                    detail="Move superseded bullets to os/career/MEMORY-archive.md (append-only). Needs judgment "
                           "about which bullets are spent, so an OUTCRY session does it, not this loop.",
                    owner="OUTCRY session")]


def h_stale_temp(ctx):
    """Throwaway files a killed run leaves behind: fit.py's _fit-*.docx copies (11-04 fix), Word ~$ owner
    files, and os/career .run.lock files older than 4 h."""
    out = []
    word = ctx.running("WINWORD.EXE")
    for name, d in sorted(ctx.resume_dirs.items()):
        if not d.exists() or word:
            continue
        for pat in ("_fit-*.docx", "~$*.docx"):
            for f in sorted(d.glob(pat)):
                age = (ctx.now - dt.datetime.fromtimestamp(f.stat().st_mtime)).total_seconds() / 3600
                if age >= 2:
                    out.append(F(str(f), "stale Word temp file %s\\%s (%.0f h old)" % (d.name, f.name, age), "delete",
                                 {"path": str(f), "min_age_h": 2, "no_proc": ["WINWORD.EXE"]}))
    for f in sorted(ctx.p("os/career").rglob(".run.lock")):
        age = (ctx.now - dt.datetime.fromtimestamp(f.stat().st_mtime)).total_seconds() / 3600
        if age >= 4:
            r = rel(f, ctx.repo)
            out.append(F(r, "stale run lock %s (%.0f h old)" % (r, age), "delete", {"path": r, "min_age_h": 4}))
    status = "ok" if not word else "ok (Word is running: temp files left alone)"
    return status, out


def h_tracker_missed(ctx):
    """OUTCRY-ST-Tracker-Daily (07:30) missed or was killed mid-build (11-13: a Windows restart, 0xC000013A)."""
    log = ctx.p("os/career/common-ground/runs.log")
    if ctx.now.hour < int(ctx.policy.get("tracker_check_after_hour", 9)):
        return "ok", []
    day = ctx.today.isoformat()
    lines = read_text(log).splitlines() if log.exists() else []
    today = [ln for ln in lines if ln.startswith(day)]
    if any("tracker rebuild: wrote" in ln for ln in today):
        return "ok", []
    starts = [ln for ln in today if "tracker rebuild START" in ln]
    if starts:
        t = dt.datetime.strptime(starts[-1][:16], "%Y-%m-%d %H:%M")
        if (ctx.now - t).total_seconds() < 45 * 60:
            return "ok (a rebuild started %s and may still be running)" % starts[-1][11:16], []
        why = "a rebuild started %s and never logged its result (killed?)" % starts[-1][11:16]
    else:
        why = "no rebuild logged today"
    argv = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "bin/career/common-ground-run.ps1",
            "-Tracker"]
    return "ok", [F("tracker-" + day, "S&T tracker not rebuilt today: " + why, "cmd",
                    {"argv": argv, "timeout": 1800, "pre": {"ram_mb": 800}})]


def current_facts(ctx):
    """The resume's own truth, read from bin/resume/content.py so a change there moves the checks."""
    src = read_text(ctx.p("bin/resume/content.py"))
    m = re.search(r"GPA:\s*([0-9]\.[0-9]{1,2})\s*/\s*4\.0", src)
    cov = re.search(r"Senior Equity Research Analyst \((\w+)\)", src)
    return {"gpa": m.group(1) if m else None, "coverage": cov.group(1) if cov else None}


def resume_maps(ctx):
    """label -> build key, for both folders, parsed from make_all.py and ats_plain.py."""
    src = read_text(ctx.p("bin/resume/make_all.py"))
    func_doc, cur = {}, None
    for line in src.splitlines():
        m = re.match(r"def (\w+)\(", line)
        if m:
            cur = m.group(1)
            continue
        m = re.search(r'"Lionel, Kenneth Resume - (.+?)\.docx"', line)
        if m and cur and cur not in func_doc:
            func_doc[cur] = m.group(1)
    standing = {}
    for dname in ("VARIANTS", "TAILORED"):
        m = re.search(dname + r"\s*=\s*dict\(([^)]*)\)", src)
        for k, fn in re.findall(r"(\w+)\s*=\s*(\w+)", m.group(1) if m else ""):
            if fn in func_doc:
                standing.setdefault(func_doc[fn], k)
    ats = {}
    asrc = read_text(ctx.p("bin/resume/ats_plain.py"))
    for k, _builder, label in re.findall(r'"(\w+)":\s*\("(\w+)",\s*"([^"]+)"', asrc):
        ats[label] = k
    return standing, ats


def pdf_problems(path, facts, retired):
    from pypdf import PdfReader
    r = PdfReader(str(path))
    text = "\n".join((pg.extract_text() or "") for pg in r.pages)
    probs = []
    if len(r.pages) != 1:
        probs.append("%d pages" % len(r.pages))
    if facts.get("gpa") and not re.search(r"GPA:?\s*" + re.escape(facts["gpa"]), text):
        probs.append("no 'GPA: %s'" % facts["gpa"])
    for pat in retired:
        if re.search(pat, text, re.I):
            probs.append("retired fact /%s/" % pat)
    return probs


def h_resume_drift(ctx):
    """A built PDF that no longer matches content.py (11-20: 11 tailored pages still printed 'Expected GPA: 3.8'
    and 15 said healthcare after Kenneth's 'Industrials is current'). Fix = rebuild that one page."""
    try:
        import pypdf  # noqa: F401
    except Exception:
        return "skipped: pypdf not importable", []
    facts = current_facts(ctx)
    if not facts["gpa"]:
        return "error: no GPA found in content.py", []
    retired = list(ctx.policy.get("resume_retired_patterns", []))
    old_gpa = [re.escape(x) for x in ctx.policy.get("retired_gpa", []) if x != facts["gpa"]]
    if old_gpa:
        retired.append(r"GPA:?\s*(?:%s)(?!\d)" % "|".join(old_gpa))
    frozen = set(ctx.policy.get("resume_frozen", []))
    standing, ats = resume_maps(ctx)
    out, looked = [], 0
    for folder, d in sorted(ctx.resume_dirs.items()):
        if not d.exists():
            continue
        for f in sorted(d.glob("Lionel, Kenneth Resume - *.pdf")):
            label = f.stem.split(" - ", 1)[1]
            if label in frozen:
                continue
            looked += 1
            try:
                probs = pdf_problems(f, facts, retired)
            except Exception as e:
                probs = ["unreadable (%s)" % type(e).__name__]
            if not probs:
                continue
            key = "%s/%s" % (folder, label)
            title = "%s resume '%s': %s" % (folder, label, "; ".join(probs))
            build = standing.get(label) if folder == "standing" else ats.get(label)
            if build:
                script = "bin/resume/fit_one.py" if folder == "standing" else "bin/resume/ats_plain.py"
                out.append(F(key, title, "cmd", {
                    "argv": ["py", "-3", script, build], "timeout": 900, "backup": [str(f)],
                    "pre": {"ram_mb": int(ctx.policy.get("word_ram_floor_mb", 1100)), "no_proc": ["WINWORD.EXE"],
                            "heavy": True}},
                    detail="Rebuilds this one page from content.py (Word COM, one page at a time)."))
            else:
                out.append(F(key, title, detail="No builder maps to this file name. Rebuild it by hand or add it "
                                                "to resume_frozen in policy.json if it is left as sent on purpose.",
                             owner="OUTCRY session"))
    return "ok (%d PDFs checked, GPA %s)" % (looked, facts["gpa"]), out


# Lines that talk ABOUT a GPA scale rather than state Kenneth's: posting cutoffs, form dropdown bands, ranges.
# (2026-11-21 first live scan: all three hits were form bands like "3.7-4.0" / "3.7-3.9".)
CUTOFF_RE = re.compile(r"(?i)minimum|\bmin\b\.?|at least|or higher|or above|or better|\d\.\d\s*\+|required|"
                       r"requirement|cut-?off|threshold|prefer|\bbands?\b|\brange\b|"
                       r"\d\.\d{1,2}\s*(?:-|–|—|to)\s*\d\.\d")
HISTORY_RE = re.compile(r"^\s*(?:[-*>]\s*)?\**\s*(?:20\d\d-\d\d-\d\d|\[20\d\d-\d\d-\d\d)")


def packet_line_fix(line, facts, policy):
    """Return the corrected line, or None if nothing about Kenneth is stale on it."""
    new = line
    gpa = facts.get("gpa")
    retired = [re.escape(x) for x in policy.get("retired_gpa", []) if x != gpa]
    if gpa and retired and not CUTOFF_RE.search(line):
        nums = "(?:%s)" % "|".join(retired)
        new = re.sub(r"(?i)\bexpected\s+gpa", "GPA", new)
        new = re.sub(r"(?i)(\bgpa\b[^0-9\n]{0,12}?)" + nums + r"(?![\d+])", lambda m: m.group(1) + gpa, new)
        new = re.sub(r"(?i)(?<![\d.])" + nums + r"(\s*(?:/\s*4\.0|gpa\b))", lambda m: gpa + m.group(1), new)
        if re.search(r"(?i)gpa|seton hall|mathematical finance", line):
            new = re.sub(r"(?i)(\bwith an?\s+)" + nums + r"(?![\d+])", lambda m: m.group(1) + gpa, new)
    for pat, rep in policy.get("retired_phrases", []):
        new = re.sub(pat, lambda m, rep=rep: (rep[0].upper() + rep[1:]) if m.group(0)[:1].isupper() else rep,
                     new, flags=re.I)
    return new if new != line else None


def h_packet_facts(ctx):
    """Live application packets that still state a retired fact about Kenneth (11-20: GPA 3.8 in 27 files,
    healthcare coverage in 12 packet pairs). Dated history lines and posting cutoffs are left alone."""
    facts = current_facts(ctx)
    roles = ctx.p("areas/career/roles")
    status = {}
    for f in sorted(roles.glob("*.md")) if roles.exists() else []:
        status[f.stem] = frontmatter(read_text(f)).get("status", "").strip().lower()
    out = []
    for sub in ("roles", "drafts"):
        d = ctx.p("areas/career/" + sub)
        for f in sorted(d.glob("*.md")) if d.exists() else []:
            if status.get(f.stem) not in LIVE_ROLE:
                continue
            r = rel(f, ctx.repo)
            for i, line in enumerate(read_text(f).splitlines(), 1):
                if HISTORY_RE.match(line):
                    continue
                new = packet_line_fix(line, facts, ctx.policy)
                if new is None:
                    continue
                key = "%s#%s" % (r, hashlib.sha1(line.encode("utf-8")).hexdigest()[:8])
                out.append(F(key, "%s L%d states a retired fact" % (r, i), "edit_line",
                             {"path": r, "old_line": line, "new_line": new},
                             detail="- " + line.strip()[:220] + "\n+ " + new.strip()[:220]))
    return "ok (GPA %s, coverage %s)" % (facts.get("gpa"), facts.get("coverage")), out


MWF_RE = re.compile(r"Monday \((\d{1,2})/(\d{1,2})\),? Wednesday \((\d{1,2})/(\d{1,2})\),? or Friday \((\d{1,2})/(\d{1,2})\)")
MD_RE = re.compile(r"(?<![\d/.])(1[0-2]|0?[1-9])/(3[01]|[12]\d|0?[1-9])(?![\d/])")


def next_mwf(today):
    mon = today + dt.timedelta(days=((0 - today.weekday()) % 7) or 7)
    return mon, mon + dt.timedelta(days=2), mon + dt.timedelta(days=4)


def _unsent(ctx, it):
    st = str(it.get("status", "")).lower()
    if st.startswith(("cut", "sent", "dead", "superseded", "done")):
        return False
    c = ctx.contacts.get(it["id"])
    if not c:
        return True
    if c.get("status", "").lower() in SENTISH:
        return False
    lt = parse_day(c.get("last_touch"))
    return not (lt and it["_batch_date"] and lt >= it["_batch_date"])


def h_stale_dates(ctx):
    """Unsent drafts that name a day already past (10-30: Cila's 'this Friday (10/30)' sat in SHU Drafts).
    The Monday/Wednesday/Friday call-day triple is rewritten to next week; any other past date is reported."""
    horizon = ctx.today - dt.timedelta(days=int(ctx.policy.get("stale_dates_horizon_days", 60)))
    out = []
    for it in ctx.outbox:
        bd = it["_batch_date"]
        if not bd or bd < horizon or not _unsent(ctx, it):
            continue
        body = str(it.get("body") or "")
        past = []
        for m in MD_RE.finditer(body):
            mo, da = int(m.group(1)), int(m.group(2))
            try:
                d = dt.date(bd.year, mo, da)
            except ValueError:
                continue
            if d < bd - dt.timedelta(days=120):
                d = dt.date(bd.year + 1, mo, da)
            if d < ctx.today:
                past.append(m.group(0))
        if not past:
            continue
        key = "%s:%s" % (it["_file"], it["id"])
        mwf = MWF_RE.search(body)
        if mwf:
            mon, wed, fri = next_mwf(ctx.today)
            new = "Monday (%d/%d), Wednesday (%d/%d) or Friday (%d/%d)" % (
                mon.month, mon.day, wed.month, wed.day, fri.month, fri.day)
            out.append(F(key, "unsent draft %s (%s) offers past days %s" % (it["id"], it["_file"], ", ".join(past)),
                         "replace", {"path": it["_file"], "old": mwf.group(0), "new": new},
                         detail="Rewrites the call-day line to next week. If this draft is already in SHU Outlook "
                                "Drafts, make the same edit there (the disk copy does not sync)."))
        else:
            out.append(F(key, "unsent draft %s (%s) names past date(s) %s" % (it["id"], it["_file"], ", ".join(past)),
                         detail="Not the standard call-day line, so the rewrite needs a person.",
                         owner="OUTCRY session"))
    return "ok", out


def _contact_addrs(c):
    return {a.lower() for k in ("email", "inbox") for a in EMAIL_RE.findall(c.get(k, "") or "")}


def h_sent_reconcile(ctx):
    """Mail Kenneth sent from SHU that the CRM never logged (10-29: 6 sends unlogged for 2 days; 11-10: 5 more).
    Reads the autopilot's read-only Sent Items dump; refreshes it only if Outlook is already open."""
    dump = ctx.autopilot_state / "shu-sent.json"
    fresh = False
    if dump.exists():
        try:
            fresh = json.loads(read_text(dump)).get("exported") == ctx.today.isoformat()
        except Exception:
            fresh = False
    if not fresh and not ctx.dry and ctx.running("OUTLOOK.EXE"):
        ps = ctx.p("os/career/autopilot/shu_sent_dump.ps1")
        try:
            subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps)],
                           capture_output=True, text=True, timeout=180, cwd=str(ctx.repo))
            fresh = json.loads(read_text(dump)).get("exported") == ctx.today.isoformat()
        except Exception:
            fresh = False
    if not fresh:
        return "skipped: no Sent Items dump from today and Outlook is not open", []
    last_sent = json.loads(read_text(dump)).get("last_sent", {})
    window = ctx.today - dt.timedelta(days=int(ctx.policy.get("sent_window_days", 30)))
    by_addr = {}
    for cid, c in ctx.contacts.items():
        for a in _contact_addrs(c):
            by_addr.setdefault(a, []).append(cid)
    drafted = {(str(it.get("to", "")).lower(), it["id"]) for it in ctx.outbox}
    out = []
    for addr, day in sorted(last_sent.items()):
        d = parse_day(day)
        if not d or d < window or addr not in by_addr:
            continue
        ids = by_addr[addr]
        if len(ids) > 1:
            out.append(F("%s|%s" % (addr, day), "sent %s to %s, which %d CRM contacts share: %s" % (
                day, addr, len(ids), ", ".join(ids)), detail="Pick the one it was for and log it with mark_sent.",
                owner="Kenneth"))
            continue
        cid, c = ids[0], ctx.contacts[ids[0]]
        ft, lt = parse_day(c.get("first_touch")), parse_day(c.get("last_touch"))
        ours = (addr, cid) in drafted
        if not ft:
            argv = ["py", "-3", "bin/network/mark_sent.py", cid, "--date", d.isoformat(), "--mailbox", "outlook"]
            out.append(F("%s|%s" % (cid, day), "SHU sent %s to %s (%s), CRM shows no first touch" % (day, cid, addr),
                         "cmd", {"argv": argv, "timeout": 120}, auto_ok=ours,
                         detail="" if ours else "No outbox draft to this address, so it may not be recruiting mail: "
                                                "approve only if it was."))
        elif (lt or ft) < d:
            argv = ["py", "-3", "bin/network/mark_sent.py", cid, "--date", d.isoformat(), "--mailbox", "outlook",
                    "--reengage"]
            out.append(F("%s|%s" % (cid, day), "SHU sent %s to %s, CRM last touch is %s" % (day, cid, lt or ft),
                         "cmd", {"argv": argv, "timeout": 120}, auto_ok=False,
                         detail="A later message to someone already touched: a follow-up or a reply. Logs it as a "
                                "new outbound message (mark_sent --reengage)."))
    return "ok (%d addresses in the dump)" % len(last_sent), out


def h_shu_recipients(ctx):
    """SHU Outlook drafts whose recipient never resolved, so the server copy has no address (10-29 and 11-20:
    COM `.To = <string>` drafts synced with toRecipients null). Runs only while Outlook is already open."""
    if not ctx.running("OUTLOOK.EXE"):
        return "skipped: Outlook is not open (this loop never opens it: ~1.2 GB)", []
    jf = ctx.state / "shu-drafts.json"
    if not ctx.dry or not jf.exists():
        ps = ctx.p(HERE_REL + "/shu_drafts_check.ps1")
        try:
            r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ps),
                                "-Out", str(jf)], capture_output=True, text=True, timeout=240, cwd=str(ctx.repo))
        except subprocess.TimeoutExpired:
            return "error: drafts check timed out", []
        if r.returncode == 3:
            return "skipped: Outlook is not open", []
        if r.returncode != 0:
            return "error: drafts check rc=%d %s" % (r.returncode, (r.stdout or r.stderr).strip()[-200:]), []
    data = json.loads(read_text(jf))
    rows = data.get("unresolved") or []
    if isinstance(rows, dict):
        rows = [rows]
    out = []
    for row in rows:
        recips = row.get("recipients") or []
        if isinstance(recips, dict):
            recips = [recips]
        found = set(a.lower() for a in EMAIL_RE.findall(str(row.get("to", ""))))
        for rc in recips:
            found |= set(a.lower() for a in EMAIL_RE.findall("%s %s" % (rc.get("name", ""), rc.get("address", ""))))
        key = row.get("entry_id", "")
        title = "SHU draft '%s' to '%s': recipient not resolved" % (row.get("subject", "")[:60], row.get("to", ""))
        if len(found) == 1 and len(recips) <= 1 and key:
            addr = found.pop()
            argv = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                    HERE_REL + "/shu_draft_fix.ps1", "-EntryId", key, "-Address", addr]
            out.append(F(key, title, "cmd", {"argv": argv, "timeout": 180, "pre": {"need_proc": ["OUTLOOK.EXE"]}},
                         detail="Re-adds the same address, resolves it, saves, and syncs only if the Outbox is "
                                "empty. Drafts only: the script has no Send call."))
        else:
            out.append(F(key or title, title, detail="%d recipients / %d addresses: fix by hand." % (
                len(recips), len(found)), owner="Kenneth"))
    return "ok (%s drafts read)" % data.get("drafts_read", "?"), out


def _git(ctx, *args, timeout=60):
    return subprocess.run(["git", "-C", str(ctx.repo)] + list(args), capture_output=True, timeout=timeout)


def h_sender_pin(ctx):
    """The S&T sender refuses to run when a pinned file's bytes differ from MANIFEST.json. OUTCRY owns four of
    them (send_day.py, mark_sent.py, confirmed-claims.json, os/career/outreach/*): an accidental edit there
    voids Ultron's pin. Forge-owned drift is ANVIL's delta and is only reported."""
    pinned = ctx.pinned
    if not pinned:
        return "skipped: no MANIFEST.json", []
    ours, theirs = [], []
    for p, h in sorted(pinned.items()):
        f = ctx.p(p)
        live = sha256_file(f) if f.exists() else "missing"
        if live != h:
            (ours if p.startswith(WRITE_ROOTS) else theirs).append((p, h))
    out = []
    for p, h in ours:
        commit = None
        try:
            revs = _git(ctx, "log", "-n", "60", "--format=%H", "--", p).stdout.decode().split()
            for c in revs:
                blob = _git(ctx, "show", "%s:%s" % (c, p)).stdout
                if hashlib.sha256(blob).hexdigest() == h:
                    commit = c
                    break
        except Exception:
            commit = None
        title = "OUTCRY file %s no longer matches the sender pin (voids it)" % p
        if commit:
            out.append(F(p + "|" + h[:12], title, "restore", {"path": p, "commit": commit, "sha256": h},
                         auto_ok=False, detail="Puts back the exact bytes the manifest hashed (from %s). Approve "
                                               "only if the edit was an accident; an intended change needs a new "
                                               "Ultron delta instead." % commit[:10]))
        else:
            out.append(F(p + "|" + h[:12], title, detail="No commit in the last 60 holds the pinned bytes.",
                         owner="ANVIL / Ultron"))
    if theirs:
        verdict = latest_regate(ctx)
        key = "forge|" + hashlib.sha1(json.dumps(theirs).encode()).hexdigest()[:10]
        out.append(F(key, "sender pin moved: %d forge file(s) differ from MANIFEST.json" % len(theirs),
                     detail="Files: %s\nLatest audit: %s\nANVIL's delta, not OUTCRY's. The manifest write is Kenneth's "
                            "keystroke, only at a digest an audit marks SHIP and says to write." % (
                                ", ".join(p for p, _ in theirs), verdict), owner="ANVIL / Kenneth"))
    return "ok (%d pinned files)" % len(pinned), out


def latest_regate(ctx):
    d = ctx.p("os/forge/audits")
    files = sorted(d.glob("*st-autosend-regate*.md")) if d.exists() else []
    if not files:
        return "none found"
    fm = frontmatter(read_text(files[-1]))
    return "%s: %s" % (files[-1].name, fm.get("verdict", "?")[:240])


def suite_argv(ctx, suite):
    """bin/career and bin/network suites are plain scripts ("exit 1 on any failure"); the rest are pytest."""
    try:
        src = read_text(ctx.p(suite))
    except Exception:
        src = ""
    if re.search(r"(?m)^\s*(?:import|from) (?:unittest|pytest)\b", src):
        return [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", suite]
    return [sys.executable, suite]


def h_tests(ctx):
    """OUTCRY's own test suites. A red suite is a code fault: report-only here; the optional model tier
    (heal-agent.ps1) may draft a fix for approval."""
    out, ran = [], 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for suite in ctx.policy.get("test_suites", []):
        f = ctx.p(suite)
        if not f.exists():
            continue
        ran += 1
        argv = suite_argv(ctx, suite)
        try:
            r = subprocess.run(argv, capture_output=True, text=True, timeout=int(ctx.policy.get("test_timeout_s", 300)),
                               cwd=str(ctx.repo), env=env)
            rc, tail = r.returncode, (r.stdout + r.stderr).strip().splitlines()[-25:]
        except subprocess.TimeoutExpired:
            rc, tail = -1, ["timed out"]
        if rc not in (0,):
            out.append(F(suite, "test suite %s is red (rc=%d)" % (suite, rc), detail="\n".join(tail),
                         owner="OUTCRY session / heal-agent", llm_ok=True))
    return "ok (%d suites)" % ran, out


# (A git-config watch for regate 8's RG8-P1-1 was drafted here and removed on 2026-11-21: reading
# .git/config is denied to this seat, and fleet git safety is ANVIL's lane. A script must not read what
# the seat itself may not.)

HEALERS = [
    ("memory-lf", h_memory_lf),
    ("memory-size", h_memory_size),
    ("stale-temp", h_stale_temp),
    ("tracker-missed", h_tracker_missed),
    ("resume-drift", h_resume_drift),
    ("packet-facts", h_packet_facts),
    ("stale-dates", h_stale_dates),
    ("sent-reconcile", h_sent_reconcile),
    ("shu-recipients", h_shu_recipients),
    ("sender-pin", h_sender_pin),
    ("tests", h_tests),
]
HEALER_FN = dict(HEALERS)


# ----------------------------------------------------------------------------------------------- policy

def load_policy(repo):
    try:
        return json.loads(read_text(Path(repo) / HERE_REL / "policy.json"))
    except Exception:
        return {"ratified_by_kenneth": False, "healers": {}}


def effective_mode(policy, healer):
    """off | propose | auto. Auto needs all three: ratified policy, mode auto, healer on AUTO_ELIGIBLE."""
    mode = (policy.get("healers", {}).get(healer, {}) or {}).get("mode", "propose")
    if mode == "off":
        return "off"
    if mode == "auto" and policy.get("ratified_by_kenneth") is True and healer in AUTO_ELIGIBLE:
        return "auto"
    return "propose"


# ----------------------------------------------------------------------------------------------- apply

class Refused(Exception):
    pass


def _check_write(ctx, path, kind):
    p = Path(path)
    absp = (p if p.is_absolute() else ctx.p(path)).resolve()
    r = rel(absp, ctx.repo)
    in_resume = any(str(absp).lower().startswith(str(d.resolve()).lower() + os.sep) for d in ctx.resume_dirs.values())
    in_state = str(absp).lower().startswith(str(ctx.state.resolve()).lower() + os.sep)
    if in_resume:
        if kind != "delete" or not re.match(r"^(_fit-[0-9a-f]+|~\$.*)\.docx$", absp.name):
            raise Refused("resume folders take only temp-file deletes (rebuilds go through the build scripts)")
        return absp
    if in_state:
        return absp
    if r == str(absp) or not r.startswith(WRITE_ROOTS):
        raise Refused("outside OUTCRY's write roots: %s" % r)
    if r in SELF_PROTECTED or r.startswith(HERE_REL + "/"):
        raise Refused("the loop's own folder is not editable by a ticket: %s" % r)
    if kind == "edits" and r.startswith("os/career/outreach/"):
        raise Refused("os/career/outreach/** holds the sender's gates; a model repair never edits it: %s" % r)
    if r in ctx.pinned and kind != "restore":
        raise Refused("pinned by the S&T sender (MANIFEST.json); editing it voids the pin: %s" % r)
    if kind == "delete" and absp.name != ".run.lock":
        raise Refused("deletes inside the repo are limited to stale .run.lock files")
    return absp


def _backup(ctx, absp, ticket_id):
    if not absp.exists():
        return None
    dest = ctx.state / "backups" / ctx.today.isoformat() / ticket_id / absp.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(absp, dest)
    return dest


def cmd_allowed(argv):
    line = " ".join(argv)
    return any(re.match(p, line) for p in ALLOWED_CMDS)


def _pre_ok(ctx, pre):
    pre = pre or {}
    if pre.get("ram_mb") and 0 <= ctx.ram() < pre["ram_mb"]:
        return "RAM %d MB free < %d floor" % (ctx.ram(), pre["ram_mb"])
    for im in pre.get("no_proc", []):
        # Word takes a few seconds to exit after a build; on 11-21 five of eight back-to-back rebuilds deferred on
        # the previous build's closing WINWORD. Wait for it to settle before giving up (not in tests: _procs set).
        waited = 0
        while ctx.running(im) and ctx._procs is None and waited < int(pre.get("settle_s", 90)):
            time.sleep(5)
            waited += 5
        if ctx.running(im):
            return "%s is running" % im
    for im in pre.get("need_proc", []):
        if not ctx.running(im):
            return "%s is not running" % im
    return None


def apply_fix(ctx, t, runner=None):
    """Apply one ticket's fix. Returns (status, note); status in applied | failed | deferred | stale | refused."""
    kind, fix = t["kind"], t.get("fix") or {}
    try:
        if kind == "report":
            return "refused", "report-only: " + (t.get("owner") or "a person") + " has to act"
        if kind == "lf":
            p = _check_write(ctx, fix["path"], kind)
            b = p.read_bytes()
            if b"\r\n" not in b:
                return "stale", "already LF"
            _backup(ctx, p, t["id"])
            p.write_bytes(b.replace(b"\r\n", b"\n"))
            return "applied", "CRLF -> LF"
        if kind == "delete":
            p = _check_write(ctx, fix["path"], kind)
            if not p.exists():
                return "stale", "already gone"
            why = _pre_ok(ctx, {"no_proc": fix.get("no_proc", [])})
            if why:
                return "deferred", why
            age = (ctx.now - dt.datetime.fromtimestamp(p.stat().st_mtime)).total_seconds() / 3600
            if age < fix.get("min_age_h", 2):
                return "deferred", "too fresh (%.1f h)" % age
            _backup(ctx, p, t["id"])
            p.unlink()
            return "applied", "deleted"
        if kind in ("edit_line", "replace"):
            p = _check_write(ctx, fix["path"], kind)
            raw = p.read_bytes()
            txt = raw.decode("utf-8")
            if kind == "edit_line":
                lines = txt.split("\n")
                hits = [i for i, ln in enumerate(lines) if ln.rstrip("\r") == fix["old_line"]]
                if len(hits) != 1:
                    return "stale", "the line is no longer there exactly once (%d hits)" % len(hits)
                i = hits[0]
                eol = "\r" if lines[i].endswith("\r") else ""
                lines[i] = fix["new_line"] + eol
                new = "\n".join(lines)
            else:
                n = txt.count(fix["old"])
                if n == 0:
                    return "stale", "text no longer present"
                new = txt.replace(fix["old"], fix["new"])
                if p.suffix == ".json":
                    json.loads(new)  # must stay valid
            _backup(ctx, p, t["id"])
            p.write_bytes(new.encode("utf-8"))
            return "applied", "edited %s" % fix["path"]
        if kind == "restore":
            p = _check_write(ctx, fix["path"], kind)
            blob = _git(ctx, "show", "%s:%s" % (fix["commit"], fix["path"])).stdout
            if hashlib.sha256(blob).hexdigest() != fix["sha256"]:
                return "refused", "the commit's bytes do not hash to the pinned value"
            _backup(ctx, p, t["id"])
            p.write_bytes(blob)
            return "applied", "restored the pinned bytes from %s" % fix["commit"][:10]
        if kind == "cmd":
            argv = list(fix["argv"])
            if not cmd_allowed(argv):
                return "refused", "command not on the allowlist: " + " ".join(argv)
            why = _pre_ok(ctx, fix.get("pre"))
            if why:
                return "deferred", why
            for b in fix.get("backup", []):
                bp = Path(b)
                if bp.exists():
                    _backup(ctx, bp, t["id"])
            run = runner or (lambda a, to: subprocess.run(a, capture_output=True, text=True, timeout=to,
                                                          cwd=str(ctx.repo)))
            try:
                r = run(argv, int(fix.get("timeout", 600)))
            except subprocess.TimeoutExpired:
                return "failed", "timed out"
            tail = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()[-3:]
            if r.returncode != 0:
                return "failed", "rc=%d %s" % (r.returncode, " | ".join(tail))[:400]
            return "applied", ("ok " + " | ".join(tail))[:400]
        if kind == "edits":
            return apply_edits(ctx, t, runner)
        return "refused", "unknown fix kind " + kind
    except Refused as e:
        return "refused", str(e)
    except Exception as e:
        return "failed", "%s: %s" % (type(e).__name__, e)


def apply_edits(ctx, t, runner=None):
    """A model-drafted repair (heal-agent.ps1): exact-substring edits, applied together, kept only if the
    failing suite goes green; otherwise every file is put back."""
    fix = t["fix"]
    edits = json.loads(read_text(ctx.p(fix["edits_file"]))).get("edits", [])
    if not edits:
        return "refused", "no edits"
    plan = []
    for e in edits:
        p = _check_write(ctx, e["path"], "edits")
        if p.suffix not in (".py", ".md", ".json", ".ps1", ".txt", ".yml", ".yaml"):
            raise Refused("file type not editable by a model repair: " + e["path"])
        txt = p.read_bytes().decode("utf-8")
        if not e.get("old") or txt.count(e["old"]) != 1:
            return "stale", "edit for %s: old text found %d times (need exactly 1)" % (e["path"], txt.count(e["old"] or "\0"))
        plan.append((p, txt, e))
    saved = {}
    for p, txt, e in plan:
        saved.setdefault(p, p.read_bytes())
        _backup(ctx, p, t["id"])
    for p, _txt, e in plan:
        cur = p.read_bytes().decode("utf-8")
        p.write_bytes(cur.replace(e["old"], e.get("new", ""), 1).encode("utf-8"))
    suite = fix.get("verify")
    if suite:
        run = runner or (lambda a, to: subprocess.run(a, capture_output=True, text=True, timeout=to, cwd=str(ctx.repo),
                                                      env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1")))
        r = run(suite_argv(ctx, suite), 300)
        if r.returncode != 0:
            for p, b in saved.items():
                p.write_bytes(b)
            return "failed", "suite still red after the edits; all files put back"
    return "applied", "%d edit(s) applied, %s green" % (len(plan), suite or "no suite")


# ----------------------------------------------------------------------------------------------- tickets

def tickets_path(ctx):
    return ctx.p(HERE_REL + "/tickets.json")


def load_tickets(ctx):
    try:
        return json.loads(read_text(tickets_path(ctx)))
    except Exception:
        return {}


def save_tickets(ctx, T):
    p = tickets_path(ctx)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((json.dumps(T, indent=1, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))


def log(ctx, msg):
    p = ctx.p(HERE_REL + "/heal.log")
    p.parent.mkdir(parents=True, exist_ok=True)
    # Wall-clock time, not ctx.now: an approve batch of Word rebuilds runs for many minutes, and the log has to
    # say when each fix actually landed (2026-11-21: every line carried the batch's start time).
    with open(p, "ab") as fh:
        fh.write(("%s  %s\n" % (now_s(), msg)).encode("utf-8"))


def scan(ctx, T, only=None):
    """Run every enabled healer; upsert tickets; resolve what went away. Returns {healer: status}."""
    stamp = now_s(ctx.now)
    results = {}
    for name, fn in HEALERS:
        if only and name not in only:
            continue
        if effective_mode(ctx.policy, name) == "off":
            results[name] = "off"
            continue
        try:
            status, found = fn(ctx)
        except Exception as e:
            status, found = "error: %s: %s" % (type(e).__name__, str(e)[:200]), []
        results[name] = status
        if status.startswith(("skipped", "error")):
            continue
        keys = set()
        for f in found:
            i = tid(name, f["key"])
            keys.add(i)
            old = T.get(i)
            if old and old["status"] in ("open", "deferred", "failed"):
                old.update(title=f["title"], detail=f["detail"], fix=f["fix"], kind=f["kind"], seen=stamp,
                           auto_ok=f["auto_ok"], owner=f["owner"], llm_ok=f["llm_ok"])
                continue
            if old and old["status"] == "rejected":
                old["seen"] = stamp
                continue
            T[i] = dict(id=i, healer=name, key=f["key"], title=f["title"], detail=f["detail"], kind=f["kind"],
                        fix=f["fix"], owner=f["owner"], auto_ok=f["auto_ok"], llm_ok=f["llm_ok"], status="open",
                        opened=stamp, seen=stamp, updated=stamp,
                        note=("recurred after %s %s" % (old["status"], old.get("updated", ""))) if old else "")
        for i, t in T.items():
            if t["healer"] == name and i not in keys and t["status"] in ("open", "deferred", "failed", "applied"):
                if t["status"] != "applied":
                    t["note"] = "gone on the %s scan" % stamp
                t["status"], t["updated"] = "resolved", stamp
    return results


# Healers whose fix proves itself (the script checks its own result), so a re-scan would only cost time.
SELF_VERIFYING = {"shu-recipients"}


def _refresh(ctx):
    ctx._contacts = ctx._outbox = ctx._pinned = None


def do_apply(ctx, T, i, by, runner=None):
    """Apply one ticket, then look again: a fix only counts if the problem is gone on a fresh scan."""
    t = T[i]
    if t["status"] not in ("open", "deferred", "failed"):
        return "skip", "ticket is %s" % t["status"]
    if ctx.dry:
        return "would-apply", (" ".join(t["fix"]["argv"]) if t["kind"] == "cmd" else t["kind"])
    status, note = apply_fix(ctx, t, runner)
    final = {"applied": "applied", "deferred": "deferred", "failed": "failed"}.get(status, "open")
    if status in ("applied", "stale"):
        _refresh(ctx)
        if t["healer"] in HEALER_FN and t["healer"] not in SELF_VERIFYING:
            scan(ctx, T, only={t["healer"]})
            if T[i]["status"] == "resolved":
                final = "resolved"
            elif status == "applied":
                status, final, note = "failed", "failed", note + "; problem still present after the fix"
        elif t["healer"] == "llm-repair" and status == "applied":
            scan(ctx, T, only={"tests"})
    if status == "refused":
        T[i]["auto_ok"] = False  # deterministic: the auto pass would only refuse it again
    T[i].update(status=final, updated=now_s(), note="%s by %s: %s" % (status, by, note))
    log(ctx, "%s %s [%s] %s -> %s: %s" % (by, i, t["healer"], t["title"][:90], status, note[:200]))
    return status, note


def auto_pass(ctx, T, runner=None):
    done, heavy = [], 0
    cap = int(ctx.policy.get("max_auto_per_run", 6))
    for i in sorted(T):
        t = T[i]
        if len(done) >= cap:
            break
        if t["status"] not in ("open", "deferred") or t["kind"] == "report" or not t.get("auto_ok", True):
            continue
        if effective_mode(ctx.policy, t["healer"]) != "auto":
            continue
        if (t.get("fix") or {}).get("pre", {}).get("heavy"):
            if heavy >= int(ctx.policy.get("max_heavy_per_run", 1)):
                continue
            heavy += 1
        done.append((i,) + do_apply(ctx, T, i, "auto", runner))
    return done


# ----------------------------------------------------------------------------------------------- board

def render_board(ctx, T, results, applied=()):
    ratified = ctx.policy.get("ratified_by_kenneth") is True
    L = ["# Career self-healing board (OUTCRY)", "",
         "Written by `os/career/heal/heal.py` on every scan; don't hand-edit it. Last scan: **%s**." % now_s(ctx.now),
         "",
         ("Policy: **ratified** (%s). Healers set to auto fix their own tickets." % ctx.policy.get("ratified_note", "")
          if ratified else
          "Policy: **not ratified**. Nothing fixes itself yet: every fix below waits for `approve`. "
          "To let the safe ones run on their own: `py -3 os/career/heal/heal.py ratify recommended --by \"<your words>\"`."),
         "", "| healer | mode now | last scan |", "|---|---|---|"]
    for name, _fn in HEALERS:
        L.append("| %s | %s | %s |" % (name, effective_mode(ctx.policy, name), results.get(name, "not run")))
    opn = [t for t in T.values() if t["status"] in ("open", "deferred", "failed") and t["kind"] != "report"]
    rep = [t for t in T.values() if t["status"] in ("open", "deferred", "failed") and t["kind"] == "report"]
    L += ["", "## Waiting on your approval (%d)" % len(opn), ""]
    if not opn:
        L.append("Nothing.")
    for t in sorted(opn, key=lambda x: (x["healer"], x["id"])):
        L.append("- **%s** `%s` %s%s" % (t["healer"], t["id"], t["title"],
                                          " *(%s)*" % t["note"] if t.get("note") else ""))
        if t.get("detail"):
            for ln in t["detail"].splitlines()[:4]:
                L.append("  > %s" % ln)
        if t["kind"] == "cmd":
            L.append("  fix: `%s`" % " ".join(t["fix"]["argv"]))
        L.append("  approve: `py -3 os/career/heal/heal.py approve %s`" % t["id"])
    L += ["", "## Report only: someone else has to act (%d)" % len(rep), ""]
    if not rep:
        L.append("Nothing.")
    for t in sorted(rep, key=lambda x: (x["healer"], x["id"])):
        L.append("- **%s** `%s` %s (owner: %s)" % (t["healer"], t["id"], t["title"], t.get("owner") or "?"))
        for ln in (t.get("detail") or "").splitlines()[:6]:
            L.append("  > %s" % ln)
    recent = sorted((t for t in T.values() if t["status"] in ("applied", "resolved")),
                    key=lambda x: x.get("updated", ""), reverse=True)[:12]
    L += ["", "## Healed recently", ""]
    if not recent:
        L.append("Nothing yet.")
    for t in recent:
        L.append("- %s `%s` %s: %s. %s" % (t.get("updated", ""), t["id"], t["healer"], t["status"], t["title"]))
    p = ctx.p(HERE_REL + "/HEAL.md")
    p.write_bytes(("\n".join(L) + "\n").encode("utf-8"))


# ----------------------------------------------------------------------------------------------- llm tier

def llm_queue(ctx, T, n):
    pdir = ctx.p(HERE_REL + "/patches")
    q = [t for t in T.values() if t["status"] == "open" and t.get("llm_ok")
         and not (pdir / ("%s.json" % t["id"])).exists()]
    return sorted(q, key=lambda x: x["opened"])[:n]


def ingest(ctx, T):
    """Turn heal-agent's patches/<ticket>.json into approve-only `edits` tickets."""
    made = []
    for f in sorted(ctx.p(HERE_REL + "/patches").glob("*.json")):
        src = f.stem
        try:
            data = json.loads(read_text(f))
            edits = data.get("edits", [])
            assert isinstance(edits, list) and edits
            for e in edits:
                _check_write(ctx, e["path"], "edits")
        except Refused as e:
            log(ctx, "ingest %s refused: %s" % (f.name, e))
            continue
        except Exception as e:
            log(ctx, "ingest %s unreadable: %s" % (f.name, e))
            continue
        i = tid("llm-repair", f.name + hashlib.sha1(f.read_bytes()).hexdigest()[:8])
        if i in T:
            continue
        srct = T.get(src, {})
        stamp = now_s(ctx.now)
        T[i] = dict(id=i, healer="llm-repair", key=f.name, kind="edits", status="open", owner="", auto_ok=False,
                    llm_ok=False, opened=stamp, seen=stamp, updated=stamp, note="drafted by heal-agent for %s" % src,
                    title="model-drafted repair for %s: %s" % (src, str(data.get("summary", ""))[:120]),
                    detail="\n".join("%s: %d chars -> %d chars" % (e["path"], len(e.get("old", "")), len(e.get("new", "")))
                                     for e in edits),
                    fix={"edits_file": rel(f, ctx.repo), "verify": srct.get("key") if srct.get("healer") == "tests" else None})
        made.append(i)
    return made


# ----------------------------------------------------------------------------------------------- cli

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("scan")
    r = sub.add_parser("run")
    r.add_argument("--dry-run", action="store_true")
    li = sub.add_parser("list")
    li.add_argument("--all", action="store_true")
    sh = sub.add_parser("show")
    sh.add_argument("id")
    a = sub.add_parser("approve")
    a.add_argument("ids", nargs="*")
    a.add_argument("--healer")
    a.add_argument("--by", default="Kenneth (approve)")
    rj = sub.add_parser("reject")
    rj.add_argument("id")
    rj.add_argument("--note", default="")
    sub.add_parser("policy")
    ra = sub.add_parser("ratify")
    ra.add_argument("target", help="a healer name, or 'recommended' for every healer's recommended mode")
    ra.add_argument("--mode", choices=["auto", "propose", "off"])
    ra.add_argument("--by", required=True, help="Kenneth's own words, recorded in policy.json")
    lq = sub.add_parser("llm-queue")
    lq.add_argument("--max", type=int, default=1)
    sub.add_parser("ingest")
    ns = ap.parse_args(argv)

    ctx = Ctx(dry=getattr(ns, "dry_run", False))
    T = load_tickets(ctx)

    if ns.cmd in ("scan", "run"):
        results = scan(ctx, T)
        done = auto_pass(ctx, T) if ns.cmd == "run" else []
        save_tickets(ctx, T)
        ctx.p(HERE_REL + "/last-scan.json").write_bytes(
            (json.dumps({"at": now_s(ctx.now), "cmd": ns.cmd, "results": results}, indent=1) + "\n").encode("utf-8"))
        render_board(ctx, T, results, done)
        opn = sum(1 for t in T.values() if t["status"] in ("open", "deferred", "failed"))
        log(ctx, "%s%s: %d open, %d auto-applied, results %s" % (
            ns.cmd, " (dry)" if ctx.dry else "", opn, sum(1 for d in done if d[1] == "applied"),
            json.dumps({k: v.split(" (")[0] for k, v in results.items()})))
        for name, st in results.items():
            print("%-17s %-8s %s" % (name, effective_mode(ctx.policy, name), st))
        for d in done:
            print("auto %s -> %s: %s" % d)
        print("open tickets: %d  (board: os/career/heal/HEAL.md)" % opn)
        return 0
    if ns.cmd == "list":
        for t in sorted(T.values(), key=lambda x: (x["status"], x["healer"], x["id"])):
            if ns.all or t["status"] in ("open", "deferred", "failed"):
                print("%-10s %-9s %-16s %s" % (t["id"], t["status"], t["healer"], t["title"][:110]))
        return 0
    if ns.cmd == "show":
        print(json.dumps(T.get(ns.id, {"error": "no such ticket"}), indent=1, ensure_ascii=False))
        return 0
    if ns.cmd == "approve":
        ids = list(ns.ids)
        if ns.healer:
            ids += [i for i, t in sorted(T.items()) if t["healer"] == ns.healer and t["status"] in ("open", "deferred", "failed")]
        if not ids:
            print("nothing to approve")
            return 1
        rc = 0
        for i in ids:
            if i not in T:
                print("%s: no such ticket" % i)
                rc = 1
                continue
            st, note = do_apply(ctx, T, i, ns.by)
            print("%s -> %s: %s" % (i, st, note))
            rc = rc or (0 if st in ("applied", "skip") else 1)
        save_tickets(ctx, T)
        try:
            last = json.loads(read_text(ctx.p(HERE_REL + "/last-scan.json")))["results"]
        except Exception:
            last = {}
        render_board(ctx, T, last)
        return rc
    if ns.cmd == "reject":
        if ns.id not in T:
            print("no such ticket")
            return 1
        T[ns.id].update(status="rejected", updated=now_s(ctx.now), note="rejected: " + ns.note)
        save_tickets(ctx, T)
        log(ctx, "reject %s %s" % (ns.id, ns.note))
        print("rejected", ns.id)
        return 0
    if ns.cmd == "policy":
        pol = ctx.policy
        print("ratified_by_kenneth: %s  %s" % (pol.get("ratified_by_kenneth"), pol.get("ratified_note", "")))
        for name, _fn in HEALERS:
            h = pol.get("healers", {}).get(name, {})
            print("%-17s set=%-8s recommended=%-8s live=%-8s %s" % (
                name, h.get("mode", "propose"), h.get("recommended", "propose"), effective_mode(pol, name),
                "" if name in AUTO_ELIGIBLE else "(never auto)"))
        return 0
    if ns.cmd == "ratify":
        pp = ctx.p(HERE_REL + "/policy.json")
        pol = json.loads(read_text(pp))
        names = [n for n, _ in HEALERS] if ns.target == "recommended" else [ns.target]
        for n in names:
            if n not in HEALER_FN:
                print("unknown healer", n)
                return 1
            h = pol.setdefault("healers", {}).setdefault(n, {})
            h["mode"] = h.get("recommended", "propose") if ns.target == "recommended" else (ns.mode or "propose")
        pol["ratified_by_kenneth"] = True
        pol["ratified_note"] = "%s, %s: %s" % (now_s(), ns.target, ns.by)
        pp.write_bytes((json.dumps(pol, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))
        log(ctx, "ratify %s mode=%s by %s" % (ns.target, ns.mode or "recommended", ns.by))
        print("ratified:", pol["ratified_note"])
        return 0
    if ns.cmd == "llm-queue":
        print(json.dumps(llm_queue(ctx, T, ns.max), indent=1, ensure_ascii=False))
        return 0
    if ns.cmd == "ingest":
        made = ingest(ctx, T)
        save_tickets(ctx, T)
        print("new repair tickets:", ", ".join(made) or "none")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
