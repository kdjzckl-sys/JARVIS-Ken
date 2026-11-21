#!/usr/bin/env python3
"""S&T Gmail auto-send: every rule that decides whether ONE email may go out.

Pure logic. No network, no browser, no clock of its own (callers pass `now`).
The transport (transport.py) asks this file, per message, right before the
click; nothing in a queue file is trusted until it passes here again.

Authority: decisions/2026-10-26-st-outreach-auto-send.md (Kenneth, 10-26):
"I want you to be able to send emails by yourself they can't be ai and
not-personalized". Two conditions, both enforced here:

  1. CAN'T READ AS AI   bin/outbound/human_voice.check_voice == []   AND
                        the full slop lexicon (ai_tell + clarity families) == 0 hits.
                        human_voice alone excludes clarity; the decision does not.
  2. CAN'T BE GENERIC   the opening paragraph names a recipient-specific anchor
                        from THEIR contact file (desk, move, something they wrote),
                        not one shared with another live recipient, and the
                        opening hook does not appear in any other live draft or
                        any email this lane already sent.

Plus the binding terms carried over from 10-05: S&T lane only, verified address
only (the address in the queue must BE the contact file's verified `email:`),
no held claim, os/career/outreach/gate.py verdict SEND, no double first touch,
replies go to Kenneth (warm/replied contacts never auto-send), 10/day, weekdays
09:00-16:00 ET, >= 20 minutes apart at irregular minutes.

FAIL CLOSED EVERYWHERE. os/career/outreach/gate.py fails OPEN on its own load
errors because a manual send Kenneth chose must not be blocked by a scorer
bug. An auto-send has no Kenneth in the loop, so here a gate that cannot load
is a DENY.
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"
OUTBOX = REPO / "areas" / "network" / "outbox"
SUPPLY = OUTBOX / "send-day" / "supply.json"
OUTCOMES = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"
OUTREACH = REPO / "os" / "career" / "outreach"
OUTBOUND = REPO / "bin" / "outbound"
SLOP = REPO / "bin" / "slop"

SENDER = "kenneth.lionel73@gmail.com"
LANE = "s-and-t"

# ---------------------------------------------------------------- the numbers
DAILY_CAP = 10                 # decision: Gmail <= 10/day for the first 14 days.
RAMP_DAYS = 14                 # After day 14 the cap STAYS 10: raising it is a new decision.
WINDOW = (dt.time(9, 0), dt.time(16, 0))   # weekdays, US Eastern
MIN_GAP_MIN = 20               # decision floor
JITTER_MIN = (4, 41)           # next slot = last + 20 + U(4, 41) min, never on a :x0/:x5
FOLLOWUPS_ENABLED = False      # v1 sends FIRST touches only (see check_message)
FOLLOWUP_MIN_BDAYS = 5        # os/career/outreach/followups.py STEPS t1 = +5 bd
FOLLOWUP_CAP = 2               # followups.py CAP: two, then stop
HOOK_SHINGLE = 4
HOOK_MAX_SHARE = 0.25          # >25% of the hook's 4-grams found in ONE other hook = reused
HOOK_PREFIX_WORDS = 7          # identical first 7 words of the hook = a template opener
BATCH_MAX_SHARE = 0.30         # human_voice.MAX_BATCH_SHARE: now applied to the PERSONAL paragraph
BODY_MAX_SHARE = 0.60          # whole body: the lane's intro + ask repeat by design (OUTCRY spec 10-26),
                               # measured 41-50% on the 10-26 pack; above 60% the template outweighs the person

# Contact statuses that mean "nobody has answered; a cold touch is still the
# right register". Anything warmer is a relationship Kenneth writes to himself.
FIRST_OK = {"cold"}
FOLLOW_OK = {"cold", "contacted", "sent-no-reply"}
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,80}")
EMAIL = re.compile(r"[A-Za-z0-9._%+'-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


class GateUnavailable(Exception):
    """A dependency gate could not load. Callers treat this as DENY."""


# ---------------------------------------------------------------- time (no tzdata on this box)

def _nth_sunday(year: int, month: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    d += dt.timedelta(days=(6 - d.weekday()) % 7)
    return d + dt.timedelta(weeks=n - 1)


def to_eastern(t: dt.datetime) -> dt.datetime:
    """UTC -> US Eastern. DST: 2nd Sun of March 07:00 UTC to 1st Sun of Nov 06:00 UTC.
    Same rule as bin/outbound/send_cdp.py (tzdata is absent; zoneinfo raises)."""
    if t.tzinfo is None:
        raise ValueError("naive datetime: pass an aware UTC time")
    u = t.astimezone(dt.timezone.utc)
    start = dt.datetime.combine(_nth_sunday(u.year, 3, 2), dt.time(7), dt.timezone.utc)
    end = dt.datetime.combine(_nth_sunday(u.year, 11, 1), dt.time(6), dt.timezone.utc)
    off = -4 if start <= u < end else -5
    return u.astimezone(dt.timezone(dt.timedelta(hours=off)))


def in_window(now: dt.datetime) -> bool:
    t = to_eastern(now)
    return t.weekday() < 5 and WINDOW[0] <= t.time() < WINDOW[1]


def et_day(now: dt.datetime) -> str:
    return to_eastern(now).date().isoformat()


def next_slot(last_click: dt.datetime, rng: random.Random | None = None) -> dt.datetime:
    """The earliest moment the NEXT send may happen. Irregular by construction:
    20 min floor + 4..41 min jitter, then nudged off any minute divisible by 5."""
    rng = rng or random.SystemRandom()
    t = last_click + dt.timedelta(minutes=MIN_GAP_MIN + rng.randint(*JITTER_MIN),
                                  seconds=rng.randint(0, 59))
    while t.minute % 5 == 0:
        t += dt.timedelta(minutes=1)
    return t


def business_days_between(a: dt.date, b: dt.date) -> int:
    """Weekdays strictly after a, up to and including b."""
    if b <= a:
        return 0
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


# ---------------------------------------------------------------- contact file

FM = re.compile(r"\A﻿?---\r?\n(.*?)\r?\n---", re.S)


def contact(slug: str) -> dict:
    """Frontmatter of areas/network/contacts/<slug>.md, '# comments' stripped.
    {} when the slug is malformed or the file is missing (callers deny)."""
    if not SLUG.fullmatch(slug or ""):
        return {}
    p = CONTACTS / f"{slug}.md"
    if not p.is_file():
        return {}
    raw = p.read_text(encoding="utf-8-sig", errors="replace")
    m = FM.match(raw)
    fm: dict = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "\t", "-")):
                k, _, v = line.partition(":")
                v = re.sub(r"\s+#.*$", "", v.strip())
                fm[k.strip()] = v.strip().strip('"').strip("'")
    fm["_body"] = raw[m.end():] if m else raw
    return fm


def _d(v: str) -> dt.date | None:
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", v or "")
    return dt.date(int(m[1]), int(m[2]), int(m[3])) if m else None


# ---------------------------------------------------------------- dependency gates (fail closed)

# Two of the gates ship a top-level module named `score` (os/career/outreach and
# bin/slop), and human_voice imports the slop one lazily BY NAME. Loaded naively
# into one process, whichever comes second silently gets the other's module and
# every slop check "fails to load" (fail-closed, but every message denied for the
# wrong reason; measured 10-26: 20/20). So each gate is imported in a scope where
# the clashing names are absent from sys.modules, and we keep our own handles.
CLASH = ("score", "_lib", "gate", "human_voice", "send_day")
_MODS: dict[str, object] = {}

# ultron RG6-P1-2 (2026-11-20): MANIFEST pins each gate's SOURCE FILE, but `__import__(name)`
# resolves a NAME, and in one sys.path directory a package dir (`gate/__init__.py`), an
# extension module (`human_voice.<tag>.pyd`) or a stdlib-named file beats or joins the pinned
# `.py`. So every gate, and every repo sibling it imports, is loaded from its EXACT pinned path
# (spec_from_file_location), never searched for. Each gate's siblings are pre-loaded into
# sys.modules inside the CLASH scope, so the gate's own `import score` / `from _lib import ...`
# binds to the exact file. sys.path is restored after the load (the gates insert their own dirs),
# so a later stdlib import can't be answered from a gate dir.
GATE_DEPS: dict[str, tuple[tuple[str, Path], ...]] = {
    "human_voice": (("_lib", SLOP / "_lib.py"), ("score", SLOP / "score.py")),
    "outreach_gate": (("score", OUTREACH / "score.py"),),
    "slop_score": (("_lib", SLOP / "_lib.py"),),
    "send_day": (("score", OUTREACH / "score.py"), ("gate", OUTREACH / "gate.py")),
}


def _load_exact(name: str, path: Path):
    """Load module `name` from exactly `path` and register it in sys.modules."""
    if path.suffix != ".py" or not path.is_file():
        raise GateUnavailable(f"{name}: pinned source {path} is missing")
    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        raise GateUnavailable(f"{name}: no loader for {path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    try:
        spec.loader.exec_module(mod)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return mod


def _scoped(dirpath: Path, name: str, warm=None, deps: tuple = ()):
    saved = {n: sys.modules.pop(n) for n in CLASH if n in sys.modules}
    saved_path = list(sys.path)
    try:
        for dn, dp in deps:
            _load_exact(dn, Path(dp))
        mod = _load_exact(name, Path(dirpath) / f"{name}.py")
        if warm:
            warm(mod)
        return mod, {n: sys.modules[n] for n in CLASH if n in sys.modules}
    except Exception as exc:  # noqa: BLE001  any failure = gate unavailable
        raise GateUnavailable(f"{name} failed to load from {dirpath}: {exc!r}") from exc
    finally:
        sys.path[:] = saved_path
        for n in CLASH:
            sys.modules.pop(n, None)
        sys.modules.update(saved)


class _bound:
    """Run a gate call with ITS family (the exact-file siblings it was loaded with) in
    sys.modules, and sys.path restored after. human_voice._slop_rules re-imports `_lib` and
    `score` BY NAME on every call (and inserts bin/slop into sys.path each time); inside this
    scope those names hit the exact modules, outside it a package dir would win."""

    def __init__(self, key: str):
        self.key = key

    def __enter__(self):
        self.saved = {n: sys.modules.pop(n) for n in CLASH if n in sys.modules}
        self.saved_path = list(sys.path)
        sys.modules.update(_MODS.get(self.key + ".family") or {})
        return self

    def __exit__(self, *exc):
        sys.path[:] = self.saved_path
        for n in CLASH:
            sys.modules.pop(n, None)
        sys.modules.update(self.saved)
        return False


def _get(key: str, dirpath: Path, name: str, warm=None):
    if key not in _MODS:
        mod, family = _scoped(dirpath, name, warm, GATE_DEPS.get(key, ()))
        _MODS[key] = mod
        _MODS[key + ".family"] = family
    return _MODS[key]


def human_voice():
    def warm(hv):
        # Resolve its lazy slop import NOW, while `score` can only mean bin/slop/score.
        if hv._slop_rules() is None:
            raise GateUnavailable("human_voice could not load the slop lexicon")
    return _get("human_voice", OUTBOUND, "human_voice", warm)


def outreach_gate():
    return _get("outreach_gate", OUTREACH, "gate")


def preload_gates() -> list[str]:
    """Load every gate now (exact files), so the origin audit sees the whole set before any
    Chrome starts. Returns problems (a gate that won't load), never raises."""
    out = []
    for fn in (human_voice, outreach_gate,
               lambda: _get("slop_score", SLOP, "score"),
               lambda: _get("send_day", SEND_DAY, "send_day")):
        try:
            fn()
        except GateUnavailable as exc:
            out.append(f"gate unavailable: {exc}")
        except Exception as exc:  # noqa: BLE001
            out.append(f"gate load error: {exc!r}")
    return out


def outreach_score():
    outreach_gate()
    return _MODS["outreach_gate.family"]["score"]


def slop_full_hits(text: str) -> list[str]:
    """Every slop family, clarity INCLUDED (the decision says clarity and
    evidence tells). A lexicon that will not load is a hit, not a pass."""
    try:
        sc = _get("slop_score", SLOP, "score")
        lib = _MODS["slop_score.family"]["_lib"]
        lex = lib.load_lexicon()
        rules = sc.RuleSet(lex)
        hits, _ = rules.scan(lib.defang(text))
    except GateUnavailable as exc:
        return [f"slop gate unavailable: {exc}"]
    except Exception as exc:  # noqa: BLE001
        return [f"slop scan failed: {exc!r}"]
    out = []
    for fam, hl in hits.items():
        cat = lex["families"].get(fam, {}).get("category", "?")
        for h in hl[:2]:
            out.append(f"slop {cat}/{fam}: {h[1]!r}")
    return out


# ---------------------------------------------------------------- the hook

def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def opening_paragraph(body: str) -> str:
    """First paragraph after the greeting. 'Hi Alejandro,' is a greeting, the
    paragraph after it is where a generic email gives itself away."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    if paras and len(_words(paras[0])) <= 4 and paras[0].rstrip().endswith((",", "!", ":")):
        paras = paras[1:]
    if not paras:
        return ""
    first = paras[0]
    # A greeting on the same line as the text: "Hi Alejandro, you went from..."
    first = re.sub(r"\A(hi|hello|hey|dear|good (morning|afternoon))\b[^,\n]{0,40},\s*", "", first, flags=re.I)
    return first


def hook_of(body: str) -> str:
    """The opening hook: the first two sentences of the opening paragraph."""
    para = opening_paragraph(body)
    sents = re.split(r"(?<=[.?!])\s+", para)
    return " ".join(sents[:2]).strip()


def _shingles(text: str, n: int = HOOK_SHINGLE) -> set[tuple]:
    w = _words(text)
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def hook_reuse(hook: str, others: dict[str, str]) -> list[str]:
    """Reasons this hook counts as reused. `others` = {label: other hook}."""
    out = []
    mine = _shingles(hook)
    pre = _words(hook)[:HOOK_PREFIX_WORDS]
    norm = " ".join(_words(hook))
    for label, other in others.items():
        if not other:
            continue
        if norm and norm == " ".join(_words(other)):
            out.append(f"opening hook is identical to {label}")
            continue
        if len(pre) == HOOK_PREFIX_WORDS and pre == _words(other)[:HOOK_PREFIX_WORDS]:
            out.append(f"opening hook starts with the same {HOOK_PREFIX_WORDS} words as {label}")
            continue
        if mine:
            share = len(mine & _shingles(other)) / len(mine)
            if share > HOOK_MAX_SHARE:
                out.append(f"{share:.0%} of the opening hook is shared with {label}")
    return out


FACT_HEAD = re.compile(r"(?mi)^#{2,4}\s+(?P<h>[^\n]*)\n(?P<b>.*?)(?=^#{1,4}\s|\Z)", re.S)


def fact_text(fm: dict) -> str:
    """The parts of a contact file that hold sourced FACTS about the person: the
    gate table, why-them / why-this-person, talking points, background. Any
    section whose heading mentions a draft, touchpoints or notes is excluded, or a
    stored copy of the email would prove itself."""
    out = []
    for m in FACT_HEAD.finditer(fm.get("_body", "")):
        h = m.group("h").lower()
        if re.search(r"draft|touchpoint|note|log|reply|follow", h):
            continue
        if re.search(r"gate|why|talking|background|bio|source|career|about", h):
            out.append(m.group("b"))
    return "\n".join(out)


_FACT_CACHE: dict[tuple, set] = {}


def _fact_shingles(slug: str, n: int) -> set:
    p = CONTACTS / f"{slug}.md"
    try:
        key = (str(p), p.stat().st_mtime_ns, n)
    except OSError:
        return set()
    if key not in _FACT_CACHE:
        _FACT_CACHE[key] = _shingles(fact_text(contact(slug)), n)
    return _FACT_CACHE[key]


def fact_phrase(slug: str, fm: dict, paragraph: str, other_slugs: list[str], n: int = 5) -> str | None:
    """A 5-word run shared by the paragraph and this contact's fact sections, and
    by no other live recipient's fact sections (so it is about THIS person)."""
    mine = _shingles(paragraph, n) & _shingles(fact_text(fm), n)
    for o in other_slugs:
        if not mine:
            return None
        if o and o != slug and SLUG.fullmatch(o):
            mine -= _fact_shingles(o, n)
    return " ".join(sorted(mine)[0]) if mine else None


def personal_paragraph(slug: str, fm: dict, body: str, other_slugs: list[str]) -> tuple[str, list[str], list[str]]:
    """OUTCRY gate spec (10-26): in the lane's format the intro (paragraph 1) and the
    call ask (paragraph 3) repeat BY DESIGN; one paragraph is about the recipient.
    That paragraph is the one carrying the most recipient-specific anchors. It must
    carry two anchors or a full phrase, and it is what the reuse checks compare.
    Returns (paragraph, anchors found, reasons)."""
    best: tuple[str, list[str], list[str]] = ("", [], ["no content paragraph"])
    for p in content_paragraphs(body):
        found, why = personal_anchors(slug, fm, p, other_slugs)
        if not best[0] or len(found) > len(best[1]) or (not why and best[2]):
            best = (p, found, why)
    return best


def personal_anchors(slug: str, fm: dict, paragraph: str, other_slugs: list[str]) -> tuple[list[str], list[str]]:
    """(anchors found in the opening paragraph that are specific to THIS
    recipient, reasons). Anchors come from os/career/outreach/score.anchors_for,
    which already drops tokens common across the S&T book. Two further cuts:
      * the firm field alone is not personal (a colleague shares it), so
        anchors are computed with `firm` blanked;
      * an anchor that is ALSO an anchor of another live recipient is not
        specific to this one."""
    sc = outreach_score()
    fm2 = dict(fm)
    fm2["firm"] = ""
    mine = sc.anchors_for(slug, fm2)
    shared = set()
    for o in other_slugs:
        if o == slug:
            continue
        ofm = contact(o)
        if ofm:
            ofm["firm"] = ""
            shared |= {a.lower() for a in sc.anchors_for(o, ofm)}
    low = paragraph.lower()
    found = [a for a in mine
             if a.lower() not in shared and re.search(r"(?<![a-z0-9])" + re.escape(a.lower()) + r"(?![a-z0-9])", low)]
    # A verbatim 5-word run from the FACT sections of their file (gate table, why-them,
    # talking points; never a stored draft) is a retrieved multi-word phrase too.
    quoted = fact_phrase(slug, fm, paragraph, other_slugs)
    if quoted:
        found = found + [quoted]
    if not found:
        return [], ["no paragraph names anything specific to this recipient from their contact file (names nothing specific)"]
    # ultron P3-4: one distinctive word can land by accident. Two anchors, or one
    # multi-word phrase (the full desk name, or a quoted fact), is a retrieved fact.
    if len(found) < 2 and not any(" " in a for a in found):
        return found, [f"the personal paragraph carries only one recipient-specific anchor ({found[0]!r}); need two or a full phrase"]
    return found, []


# ---------------------------------------------------------------- supply (held claims)

def held_claim_ids(queue_day: str, supply: Path = SUPPLY) -> set[str]:
    """ids whose email carries a claim Kenneth has not confirmed. Unreadable, or
    built for a different day than the queue (ultron P1-4.2) = raise (deny all)."""
    try:
        d = json.loads(supply.read_text(encoding="utf-8-sig"))
    except Exception as exc:  # noqa: BLE001
        raise GateUnavailable(f"cannot read held claims from {supply}: {exc!r}") from exc
    if str(d.get("date") or "") != queue_day:
        raise GateUnavailable(f"supply.json is for {d.get('date')!r}, the queue is {queue_day}: stale held-claims list")
    held = d.get("held_claims")
    if not isinstance(held, list):
        raise GateUnavailable(f"{supply} has no held_claims list")
    return {str(h.get("id")) for h in held if isinstance(h, dict) and h.get("id")}


# Claims about Kenneth (ultron P1-4). Two layers, both deny:
#   1. bin/career/send_day.unconfirmed_claim: the manual pack's own detector,
#      re-run on the exact body about to be sent (never trusted from supply.json).
#   2. A real ALLOWLIST for auto-send only (ultron re-gate R-P1-2: a verb list let
#      7 of 9 real claims through). EVERY first-person sentence must either fully
#      match one of a few safe templates (greeting, the ask, wanting to learn,
#      scheduling, the bare school/year/major line) or contain a phrase from
#      confirmed-claims.json. Anything else goes to the manual pack, where
#      Kenneth reads it. The identity template stops at the major: "I'm a
#      sophomore at Seton Hall and cover industrials" fails.
CLAIMS_OK = OUTREACH / "confirmed-claims.json"
SEND_DAY = REPO / "bin" / "career"
FIRST_PERSON = re.compile(r"\b(?:I|I'(?:m|ve|d|ll)|me|my|mine|we|our|ours|us)\b", re.I)
_SCHOOL = r"(?:at |from )?(?:seton hall(?: university)?|stillman)"
_MAJOR = r"(?:math(?:ematical)? finance|finance|mathematics|math)"

# ultron RG4-P2-3: year in school is COMPUTED, never listed. Class of 2029 (Seton Hall, BS
# Mathematical Finance). The academic year runs Aug-Jul, so 2026-27 = sophomore and from
# 2027-08-01 junior. Same rule as os/career/autopilot class_standing. A hard-coded word list
# let "I'm a freshman" pass in AY 2026-27, and would have denied the true junior line every
# day from 2027-08-01 (a silent outage).
GRAD_YEAR = 2029
STANDINGS = {1: ("freshman", "first-year"), 2: ("sophomore", "second-year"),
             3: ("junior", "third-year"), 4: ("senior", "fourth-year")}
_YEAR_WORD = r"(?:freshman|sophomore|junior|senior|first[- ]year|second[- ]year|third[- ]year|fourth[- ]year)"


def class_standing(today: dt.date) -> tuple[str, str] | None:
    """(word, ordinal) for `today`'s academic year, or None outside the four years."""
    ay_end = today.year + (1 if today.month >= 8 else 0)
    return STANDINGS.get(4 - (GRAD_YEAR - ay_end))


def _today_et() -> dt.date:
    return to_eastern(dt.datetime.now(dt.timezone.utc)).date()


_SAFE_FIXED = (
    r"(?:hi|hello|hey|dear) [a-z][a-z .'-]{0,40}[,.!]?",                                        # greeting
    r"(?:thanks|thank you)(?: so much| again| for (?:reading|your time|considering it))?[,.!]?",  # thanks
    r"(?:best|thanks|regards|best regards|all the best),?(?: kenneth(?: lionel)?)?",              # sign-off
    r"(?:could|can|would) (?:we|i) [^.?!]{1,140}\?",                                             # the ask
    r"would you (?:be open to|have|be up for|be willing to) [^.?!]{1,140}\?",                    # the ask
    r"i(?:'d| would) (?:like|love|value|be glad|be grateful|appreciate (?:the chance|it)) (?:to )?(?:hear|learn|ask|understand|talk|chat)\b[^.?!]{0,140}[.?!]",
    r"i(?:'m| am) (?:curious|trying to (?:learn|understand)|hoping to (?:learn|understand)) (?:about |what |how |why |whether )[^.?!]{1,140}[.?!]",
    r"i(?:'ll| will| can| am|'m) (?:happy |glad )?(?:to )?(?:work|fit) around (?:your|whatever)\b[^.?!]{0,80}[.!]",
    r"i (?:study|major in) " + _MAJOR + r",? " + _SCHOOL + r"[.!]",
)
_SAFE_CACHE: dict[tuple | None, list] = {}


def safe_templates(today: dt.date) -> list:
    """The whole-sentence allowlist, with the identity line built from THIS year's standing
    only (outside the four years no identity template exists: fail closed)."""
    st = class_standing(today)
    if st not in _SAFE_CACHE:
        yr = "(?:" + "|".join(w.replace("-", "[- ]") for w in st) + ")" if st else r"(?!)"
        ident = (r"i(?:'m| am) an? " + yr + r"(?: student)? " + _SCHOOL + r"(?:,? (?:studying|majoring in) " + _MAJOR + r")?[.!]",
                 r"i(?:'m| am) an? " + yr + r"(?: student)? (?:studying|majoring in) " + _MAJOR + r",? " + _SCHOOL + r"[.!]")
        _SAFE_CACHE[st] = [re.compile(p, re.I) for p in _SAFE_FIXED + ident]
    return _SAFE_CACHE[st]


# A year-in-school claim about the WRITER that is not this year's standing denies outright, even
# inside a confirmed sentence: a standing that was true last year is false now. Anchored on the
# writer: "I'm a ...", a sentence-opening or comma-led "as a ..." (the dangling modifier whose
# subject is the writer), or the school name. A bare mid-sentence "as a" is NOT an anchor: the
# 11-19 corpus run found 7 recipient bios of that shape ("you started as a junior trader") and
# no writer claim, so "your junior traders" and "joined as a senior analyst" stay clear.
STANDING_CLAIM = re.compile(
    r"\b(?:I'?m|I am)\s+(?:now\s+|currently\s+|just\s+)?an?\s+(?:[\w.&'-]+\s+){0,3}?(?P<a>" + _YEAR_WORD + r")\b"
    r"|(?:^|,\s*)as\s+an?\s+(?:[\w.&'-]+\s+){0,3}?(?P<d>" + _YEAR_WORD + r")\b"
    r"|\b(?P<b>" + _YEAR_WORD + r")(?:\s+student)?\s+(?:at|from)\s+(?:seton hall|stillman)\b"
    r"|\b(?:seton hall|stillman)(?:\s+university)?(?:\s+math(?:ematical)?\s+finance)?\s+(?P<c>" + _YEAR_WORD + r")\b",
    re.I)


def standing_problem(sentence: str, today: dt.date) -> str | None:
    st = class_standing(today)
    for m in STANDING_CLAIM.finditer(sentence):
        w = (m.group("a") or m.group("d") or m.group("b") or m.group("c")).lower().replace(" ", "-")
        if st is None or w not in st:
            now = f"a {st[0]}" if st else "not enrolled"
            return (f"says {w!r} but Kenneth is {now} this academic year (class of {GRAD_YEAR}); "
                    f"goes manual: {sentence[:90]!r}")
    return None


# ultron RG4-P2-4: a relationship or referral asserted with no I/me ("Dana Reyes recommended
# reaching out", "Great seeing you at the panel"). "No referral or relationship the CRM doesn't
# record" is a truth rule; the transport cannot read the CRM's relationship history, so every
# such shape goes manual (fail closed). "You mentioned on the podcast..." is a public anchor and
# stays clear (the lookbehind). Measured on the real outbox corpus before landing.
RELATIONSHIP_CLAIM = re.compile(
    r"\brecommend(?:ed|s)? (?:reaching out|getting in touch|contacting|connecting|speaking|talking|you)\b"
    r"|\bsuggest(?:ed|s)? (?:reaching out|getting in touch|contacting|connecting|speaking|talking|you)\b"
    r"|(?<!you )\bmentioned (?:that )?you\b"
    r"|\b(?:passed along|passed on|gave|shared|forwarded)(?: me)? your (?:name|email|contact|details|info)\b"
    r"|\b(?:great|good|nice|lovely|a pleasure) (?:to )?(?:see|seeing|meet|meeting|chat|chatting|talk|talking|catch(?:ing)? up|connect(?:ing)?)\b"
    r"|\bfollowing up (?:on|from|after)\b"
    r"|\bas (?:discussed|promised)\b"
    r"|\bper our\b"
    r"|\breferr(?:ed|al)\b"
    r"|\bintro(?:duction)? from\b"
    # ultron RG5-P3-2 (2026-11-20): pronoun-free variants, each 0-FP on the real outbox corpus.
    # Reported speech ("Dana said you...") is deliberately NOT here: on the corpus it hits public
    # bio anchors ("Your PGIM bio says you..."); it waits for a CRM-backed check.
    r"|\b(?:thanks|thank you)(?: so much)?(?: again)? for (?!reading\b|your time\b|considering\b)"
    r"|\b(?:circling|checking|looping|coming) back\b|\bfollow(?:ing)?[- ]?up\b|\bas mentioned\b|\breconnect\w*\b",
    re.I)
# RG5-P3-2, case-sensitive on the NAME: "per Dana Reyes" / "Per Dana Reyes, ..." is a referral
# claim; "per year" is not. [Pp] because ultron's own example opens a sentence with "Per".
RELATIONSHIP_CLAIM_NAMED = re.compile(r"\b[Pp]er [A-Z][a-z]+")


def _norm_sentence(s: str) -> str:
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return " ".join(s.split())


# FRAMES (OUTCRY gate spec 10-26): the personal paragraph is written in first person
# ("...so I'd like to hear how..."), so whole-sentence templates alone would block every
# personalised email. A first-person token is allowed only INSIDE one of these frames:
# a want / curiosity / not-yet-knowing frame, a coursework-gap frame, or the scheduling
# line. Strip the frames; if ANY first-person token is left, the sentence asserts
# something about Kenneth and goes manual unless the whole sentence is confirmed.
FRAMES = [re.compile(p, re.I) for p in (
    r"\bI(?:'d| would) (?:really )?(?:like|love) to (?:hear|understand|know|learn|ask)\b",
    r"\bI(?:'m| am) (?:really )?curious\b",
    r"\bI(?:'m| am) (?:trying|hoping) to (?:learn|understand)\b",
    r"\bI (?:most |really )?want to (?:learn|understand)\b",
    r"\bI understand (?:least|less|little)\b",
    r"\bwhere I(?:'m| am) aiming\b",
    r"\bI(?:'m| am) working toward\b",
    r"\bmy coursework points\b",
    r"\bmy (?:classes|courses|coursework) (?:never|don't|do not|barely|rarely|only) (?:reach|cover|get to|touch)\b",
    r"\bworks for me\b",
    r"\bI(?:'m| am) free (?:on )?Monday, Wednesday,? (?:or|and) Friday\b",
    r"\b(?:I )?(?:will|can|'ll|am happy to|'m happy to) work around your schedule\b",
)]
# A claim with no pronoun in it ("As a former intern at X, I'd like to hear...").
# Anchored at the sentence start: the dangling-modifier shape whose implied subject is
# the writer. "...after starting in public finance at Tucker Anthony" mid-sentence is
# about the recipient (gayl-mileszko, 10-28 pack) and must not trip it.
PRONOUNLESS_CLAIM = re.compile(
    r"^(?:as an? (?:former |current |summer |fellow )?(?:intern|analyst|trader|associate|founder|co-?founder|vp|"
    r"vice president|president|captain|head)\b|having (?:interned|worked|traded|built|run|ran|founded|"
    r"started|covered|managed|led|pitched)\b|after (?:interning|working|trading|building|running|founding|starting)\b)",
    re.I)
# ultron RG2-P2-3: the same claim mid-sentence, inside an otherwise allowed line
# ("I'd like to hear..., having interned at Citadel", "a call with a former Jefferies
# intern"). Unanchored, and each shape names the WRITER, never the recipient, so
# "after starting in public finance" (gayl-mileszko) stays clear: only "interning" /
# "trading" follow "after" here.
# Re-gate 3 RG3-P2-2 (ultron 10-27): up to 2 words between "having" and the verb ("having just
# interned"), "after a summer interning", a bare "summer/former intern|analyst|trader" anywhere
# ("a Citadel summer intern"), "alum", and a parenthetical claim ("(interned at Citadel ...)").
# Fail-closed: a hit routes the message to manual, it never rewrites it.
PRONOUNLESS_CLAIM_ANY = re.compile(
    r",\s*having(?: \w+){0,2} (?:interned|worked|traded|built|run|ran|founded|started|covered|managed|led|pitched)\b"
    r"|\b(?:a|another) (?:former|fellow|current|summer)(?: [\w&.'-]+){0,3} (?:intern|analyst|trader|associate)s?\b"
    r"|\b(?:summer|former) (?:intern|analyst|trader)s?\b(?! (?:posting|program|programme|role|position|class|recruiting|application|opening)s?\b)"
    r"|\balum(?:nus|na|ni|nae)?\b"
    r"|\([^)]*\b(?:interned|interning|worked|traded|trading)\b[^)]*\)"
    r"|\bas an? \w+ who\b"
    r"|\b(?:co-?vp|vp|president|founder|co-?founder|captain) here\b"
    r"|^(?:fresh off|last summer|this summer)\b"
    r"|\bgiven an? (?:summer|semester|year)\b"
    r"|\bafter (?:(?:a|the) \w+ )?(?:interning|trading)\b",
    re.I)


def first_person_problems(body: str, ok: list[str], today: dt.date | None = None) -> list[str]:
    """ok = confirmed claims. For AUTO-send a confirmed claim unlocks a sentence
    only by WHOLE-sentence equality (case/space/end-punctuation-insensitive), so
    "co-VP of the fund and I traded at Citadel" can't ride a confirmed phrase.
    `today` (ET date) decides the true class standing; the send path passes it. Left out
    (a probe, a script), it is read from the clock."""
    today = today or _today_et()
    safe = safe_templates(today)
    okset = {_norm_sentence(o).lower().rstrip(".!?") for o in ok}
    for para in re.split(r"\n\s*\n", body.strip()):
        for s in re.split(r"(?<=[.?!])\s+|\n", para):
            s1 = _norm_sentence(s)
            if not s1:
                continue
            bad_year = standing_problem(s1, today)     # RG4-P2-3: before the confirmed unlock
            if bad_year:
                return [bad_year]
            if s1.lower().rstrip(".!?") in okset:
                continue
            if PRONOUNLESS_CLAIM.search(s1) or PRONOUNLESS_CLAIM_ANY.search(s1):
                return [f"claim about Kenneth without a pronoun (goes manual): {s1[:90]!r}"]
            if RELATIONSHIP_CLAIM.search(s1) or RELATIONSHIP_CLAIM_NAMED.search(s1):   # RG4-P2-4, RG5-P3-2
                return [f"relationship/referral claim the transport cannot check against the CRM (goes manual): {s1[:90]!r}"]
            n_fp = len(FIRST_PERSON.findall(s1))
            if n_fp == 0:
                continue
            # A template's open tail must not smuggle a second first-person clause
            # ("I'd like to hear how you trade, since I traded munis"): templates
            # count only for a sentence with exactly one first-person token.
            if n_fp == 1 and any(p.fullmatch(s1) for p in safe):
                continue
            rest = s1
            for f in FRAMES:
                rest = f.sub(" ", rest)
            if FIRST_PERSON.search(rest):
                return [f"first-person sentence not on the auto-send allowlist (Kenneth confirms claims): {s1[:90]!r}"]
    return []


# ---------------------------------------------------------------- OUTCRY gate-spec rules (10-26)

POSITIONS_NOTE = re.compile(r"(?:do not|don't|not to|never) (?:contact|reach out to|email)[^.\n]{0,90}"
                            r"\b(?:positions?|roles?|jobs?|intern\w*|recruit\w*|openings?|hiring)\b", re.I)
POSITIONS_WORD = re.compile(r"\b(?:positions?|roles?|jobs?|intern\w*|recruit\w*|openings?|hiring|"
                            r"opportunit\w+|apply|applying|application)\b", re.I)
MAX_BODY_WORDS = 100     # the outreach scorer's cold-email hard fail, restated


def ask_problem(body: str) -> str | None:
    """bin/career/send_day.lint: the call ask names Mon/Wed/Fri, offers to work
    around them, and carries no hard date (Kenneth 10-15, 10-20)."""
    try:
        sd = _get("send_day", SEND_DAY, "send_day")
        return sd.lint(body)
    except GateUnavailable as exc:
        return f"ask lint unavailable: {exc}"
    except Exception as exc:  # noqa: BLE001
        return f"ask lint failed: {exc!r}"


def content_paragraphs(body: str) -> list[str]:
    """Paragraphs minus the greeting line and the sign-off."""
    paras = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    if paras and len(_words(paras[0])) <= 4 and paras[0].rstrip().endswith((",", "!", ":")):
        paras = paras[1:]
    while paras and len(_words(paras[-1])) <= 4:
        paras = paras[:-1]
    return paras


def hooks_of_all(body: str) -> list[str]:
    """The first two sentences of every content paragraph, for comparison."""
    return [" ".join(re.split(r"(?<=[.?!])\s+", p)[:2]).strip() for p in content_paragraphs(body)]


def confirmed_claims() -> list[str]:
    try:
        v = json.loads(CLAIMS_OK.read_text(encoding="utf-8-sig"))
    except Exception as exc:  # noqa: BLE001
        raise GateUnavailable(f"cannot read {CLAIMS_OK}: {exc!r}") from exc
    if not isinstance(v, list):
        raise GateUnavailable(f"{CLAIMS_OK} is not a list")
    return [str(s).lower() for s in v if str(s).strip()]


def claim_problems(body: str, today: dt.date | None = None) -> list[str]:
    out = []
    try:
        sd = _get("send_day", SEND_DAY, "send_day")
        hit = sd.unconfirmed_claim(body)
        if hit:
            out.append(f"unconfirmed claim about Kenneth: {hit[:80]!r}")
        ok = confirmed_claims()
    except GateUnavailable as exc:
        return [f"claim gate unavailable: {exc}"]
    except Exception as exc:  # noqa: BLE001
        return [f"claim gate failed: {exc!r}"]
    out.extend(first_person_problems(body, ok, today))
    return out


def outcome_rows(path: Path = OUTCOMES) -> list[dict]:
    rows = []
    if not path.exists():
        return rows
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


# ---------------------------------------------------------------- the per-message check

def check_message(m: dict, live: list[dict], *, held: set[str], sent_hooks: dict[str, str],
                  sent_bodies: list[str], ledger_touched: dict[str, list[dict]],
                  outcomes: list[dict], gate_rows: dict[str, dict], today: dt.date) -> list[str]:
    """Every reason message `m` may NOT auto-send. Empty list = eligible.

    m              one queue item {id, to, subject, body, kind, verdict}
    live           every live draft (this queue + st-emails.json), for hook reuse
    held           ids with an unconfirmed claim
    sent_hooks     {label: hook} of every email this lane already auto-sent
    sent_bodies    bodies already auto-sent (batch-sameness history)
    ledger_touched {slug: [ledger send rows]} from the auto-send ledger
    outcomes       areas/network/learning/outcomes.jsonl rows (manual sends too)
    gate_rows      os/career/outreach/gate.score_queue over the live batch
    """
    r: list[str] = []
    slug = str(m.get("id") or "")
    to = str(m.get("to") or "").strip()
    subject = str(m.get("subject") or "")
    body = str(m.get("body") or "")
    kind = str(m.get("kind") or "")

    # --- identity and lane
    if not SLUG.fullmatch(slug):
        return [f"malformed contact id {slug!r}"]
    fm = contact(slug)
    if not fm:
        return [f"no contact file for {slug}"]
    if (fm.get("network") or "") != LANE:
        r.append(f"lane is {fm.get('network')!r}, not {LANE} (auto-send is S&T only)")
    if kind not in ("first", "followup"):
        r.append(f"kind {kind!r} is not 'first' or 'followup'")
    if kind == "followup" and not FOLLOWUPS_ENABLED:
        r.append("follow-ups stay manual in v1: the transport composes a NEW thread, and a 'RE:' subject "
                 "on a new thread fakes a reply (itself a spam tell). Needs an in-thread reply transport")
    # A queue that carries a verdict must say SEND. A pack without one (the E-Club
    # drafts.json format) gets its MD rule from the scorer's resolved level below.
    if "verdict" in m and str(m.get("verdict") or "") != "SEND":
        r.append(f"queue verdict is {m.get('verdict')!r}; only SEND auto-sends (an MD gate is Kenneth's call)")

    # --- verified address: the queue's `to` must BE the contact file's verified email
    fm_email = (fm.get("email") or "").strip()
    if not EMAIL.fullmatch(to):
        r.append(f"recipient {to!r} is not one address")
    elif to.lower() != fm_email.lower():
        r.append("recipient is not the contact file's `email:` (a guessed or edited address never auto-sends)")
    # OUTCRY's field is `email_status`. When present it decides alone (pattern/blank
    # never sends); older files without it fall back to channel_verified/email_verified.
    if "email_status" in fm:
        if (fm.get("email_status") or "").strip().lower() != "verified":
            r.append(f"contact file email_status is {fm.get('email_status')!r}, not verified")
    elif (fm.get("channel_verified") or "") != "verified" and not _d(fm.get("email_verified", "")):
        r.append("contact file does not mark the address verified")
    pat = (fm.get("email_pattern") or "").strip().lower()
    if pat and pat == to.lower():
        r.append("recipient is the pattern-tier guess")
    if (fm.get("blocked_by") or "").strip():
        r.append(f"blocked_by {fm.get('blocked_by')!r} (one door per firm)")

    # --- claims Kenneth has not confirmed (ultron P1-4: re-derived from the body, not trusted)
    if slug in held or m.get("hold_claim") or fm.get("hold_claim"):
        r.append("holds an unconfirmed claim (supply.json held_claims / contact hold_claim); Kenneth confirms first")
    r.extend(claim_problems(body, today))
    # --- OUTCRY spec: the ask, the length, and "don't contact us about positions"
    lint = ask_problem(body)
    if lint:
        r.append(f"ask lint (send_day): {lint}")
    nw = len(_words(" ".join(content_paragraphs(body))))
    if nw > MAX_BODY_WORDS:
        r.append(f"body is {nw} words (max {MAX_BODY_WORDS} for a cold email)")
    if POSITIONS_NOTE.search(fm.get("_body", "")) and POSITIONS_WORD.search(subject + "\n" + body):
        r.append("the contact file says the firm asks not to be contacted about positions, and the email mentions one")
    # --- address health flags mail_sync / send_day write into the contact file
    for flag in ("email_bounced", "email_dead"):
        if (fm.get(flag) or "").strip():
            r.append(f"contact file marks {flag}: {fm.get(flag)!r}")

    # --- relationship state: replies go to Kenneth, never an automated touch
    status = (fm.get("status") or "").strip().lower()
    if status.startswith("cut"):
        r.append(f"status {status!r}: contact was cut")
    out_rows = [o for o in outcomes if o.get("id") == slug]
    if any(o.get("replied_at") for o in out_rows):
        r.append("this contact has replied: the conversation is Kenneth's")
    if any(o.get("bounced_at") for o in out_rows):
        r.append("an earlier email to this contact bounced")
    first_touch = _d(fm.get("first_touch", "")) or min(
        (d for d in (_d(o.get("sent_at", "")) for o in out_rows) if d), default=None)
    mine = ledger_touched.get(slug, [])
    if kind == "first":
        if status not in FIRST_OK:
            r.append(f"status {status!r}: a first touch auto-sends only to a cold contact")
        if first_touch or out_rows or mine or fm.get("first_touch_mailbox"):
            r.append("already first-touched (contact file / outcomes / ledger / other mailbox): no double first touch")
    elif kind == "followup":
        if status not in FOLLOW_OK:
            r.append(f"status {status!r}: follow-ups auto-send only while nobody has answered")
        last = max([d for d in (_d(fm.get("last_touch", "")), first_touch) if d]
                   + [d for d in (_d(x.get("day", "")) for x in mine) if d], default=None)
        if not first_touch and not mine:
            r.append("follow-up with no recorded first touch")
        elif last and business_days_between(last, today) < FOLLOWUP_MIN_BDAYS:
            r.append(f"last touch {last} is under {FOLLOWUP_MIN_BDAYS} business days ago")
        n_follow = sum(1 for x in mine if x.get("kind") == "followup")
        if n_follow >= FOLLOWUP_CAP:
            r.append(f"{n_follow} follow-ups already auto-sent; the cadence stops at {FOLLOWUP_CAP}")

    # --- Kenneth's condition 1: cannot read as AI. check_voice and the FULL slop
    # lexicon, per message. A slop hit (e.g. tricolon on a factual career list,
    # OUTCRY spec) is never a silent drop: the reason goes back with the draft.
    try:
        hv = human_voice()
        with _bound("human_voice"):          # RG6-P1-2: its by-name slop import binds the exact files
            voice = list(hv.check_voice(subject, body))
        for why in voice:
            r.append(f"human_voice: {why}")
    except GateUnavailable as exc:
        hv = None
        r.append(f"human_voice gate unavailable: {exc}")
    for h in slop_full_hits(subject + "\n" + body):
        r.append(h)

    # --- Kenneth's condition 2: cannot be generic. The intro and the ask repeat by
    # design (OUTCRY spec); the PERSONAL paragraph must not, and the shared part
    # must not swallow the email.
    try:
        para, _, why = personal_paragraph(slug, fm, body, [str(x.get("id")) for x in live])
        r.extend(why)
    except GateUnavailable as exc:
        para, why = "", [str(exc)]
        r.append(f"anchor gate unavailable: {exc}")
    hook = " ".join(re.split(r"(?<=[.?!])\s+", para)[:2]).strip()
    if why:
        pass        # no personal paragraph: already denied; comparing the intro only adds noise
    elif len(_words(hook)) < 6:
        r.append("no personal paragraph long enough to check")
    else:
        others = {}
        for x in live:
            if x.get("id") != slug:
                for i, h in enumerate(hooks_of_all(str(x.get("body") or ""))):
                    others[f"live draft {x.get('id')} para {i + 1}"] = h
        others.update(sent_hooks)
        r.extend(hook_reuse(hook, others))
        other_bodies = [str(x.get("body") or "") for x in live if x.get("id") != slug] + list(sent_bodies)
        theirs = set().union(*(_shingles(b, 5) for b in other_bodies)) if other_bodies else set()
        mine = _shingles(para, 5)
        if mine and len(mine & theirs) / len(mine) > BATCH_MAX_SHARE:
            r.append(f"{len(mine & theirs) / len(mine):.0%} of the personal paragraph is shared with other drafts/sent mail "
                     f"(max {BATCH_MAX_SHARE:.0%})")
    if hv is not None:
        with _bound("human_voice"):
            share = hv.batch_boilerplate([body] + [x.get("body", "") for x in live if x.get("id") != slug],
                                         history=sent_bodies)[0]
        if share > BODY_MAX_SHARE:
            r.append(f"{share:.0%} of the whole body is shared with other drafts/sent mail (max {BODY_MAX_SHARE:.0%}): "
                     "the template outweighs the person")

    # --- os/career/outreach/gate.py, unchanged, scored PER MESSAGE with the contact
    # file's facts (OUTCRY spec: batch-scoring the lane's format flags the designed
    # intro/ask repeat; cross-draft sameness is carried by the checks above).
    g = gate_rows.get(slug)
    if g is None:
        r.append("outreach gate did not score this message")
    else:
        if g.get("verdict") != "SEND":
            r.append(f"outreach gate verdict {g.get('verdict')!r}")
        if g.get("level") == "md":
            r.append("resolved level is a bank/large-firm MD: the call ask stays HELD for Kenneth (levels.json md rule)")
    return r


def gate_scores(live: list[dict]) -> dict[str, dict]:
    """os/career/outreach/gate.score_queue, one message at a time, tier taken from
    the CONTACT FILE ONLY (a pack with no tier field scored as 'unknown' and blinded
    the MD rule). ultron RG4-P3-1: the queue item never sets the tier, or a pack could
    pick its own level and with it the MD hold; a contact file with no tier scores as
    'unknown' (a contact-file fix for OUTCRY). Raises GateUnavailable."""
    g = outreach_gate()
    out: dict[str, dict] = {}
    for x in live:
        sid = str(x.get("id") or "")
        if not SLUG.fullmatch(sid):
            continue
        tier = (contact(sid).get("tier") or "").strip() or "unknown"
        try:
            out.update(g.score_queue([{"id": sid, "subject": x.get("subject", ""),
                                       "body": x.get("body", ""), "tier": tier}]))
        except Exception as exc:  # noqa: BLE001
            raise GateUnavailable(f"outreach gate failed to score {sid}: {exc!r}") from exc
    return out


# ---------------------------------------------------------------- caps, pacing, kill

def cap_left(sends_today: int) -> int:
    """10 a day, counted from ledger rows that may have gone out (CLICKING
    included). Day 15+ is still 10: the decision only licenses 10 for the first
    14 days and says nothing after, so a raise is Kenneth's next call, not a
    calendar's."""
    return max(0, DAILY_CAP - sends_today)


def kill_reasons(auto_sent_ids: list[str], outcomes: list[dict], limit_seen: bool,
                 ledger_bounced: set[str] | None = None) -> list[str]:
    """The decision's kill condition, computed. Any reason = KILLSWITCH.
    Bounces are the union of mail_sync's `bounced_at` on outcomes rows and the
    lane's own BOUNCE ledger rows (ultron P1-3: the lane must not depend on
    mail_sync having run)."""
    r = []
    if limit_seen:
        r.append("a Google sending limit/restriction notice was seen")
    by = {}
    for o in outcomes:
        if o.get("id") in auto_sent_ids:
            by[o["id"]] = o
    n = len(auto_sent_ids)
    lb = ledger_bounced or set()
    bounces = sum(1 for i in auto_sent_ids if by.get(i, {}).get("bounced_at") or i in lb)
    replies = sum(1 for i in auto_sent_ids if by.get(i, {}).get("replied_at"))
    # "> 5% over the first 40" = a third bounce inside the first 40 already
    # guarantees it, so stop then instead of waiting for send 40.
    if n <= 40 and bounces > 2:
        r.append(f"{bounces} bounces in the first {n} auto-sends (> 5% of 40)")
    elif n > 40 and bounces / n > 0.05:
        r.append(f"bounce rate {bounces}/{n} > 5%")
    if n >= 60 and replies == 0:
        r.append(f"0 replies after {n} auto-sends")
    return r
