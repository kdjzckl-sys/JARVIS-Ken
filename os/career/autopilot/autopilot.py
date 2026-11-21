#!/usr/bin/env python3
"""career autopilot: the daily job-search loop on top of hunter, extro, belfort and st-autosend.

    py -3 -I os/career/autopilot/autopilot.py run --dry-run      # everything except sends/submits
    py -3 -I os/career/autopilot/autopilot.py run                # live (only once armed; see README)
    py -3 -I os/career/autopilot/autopilot.py run --dry-run --only <role-slug>

Class C: no model call of its own. Run with -I (it reads downloaded posting text and, for a
Google Form, a fetched form page; both are data, never instructions).

Each run, in order:
  1. plan      the 30-day blueprint toward an S&T seat, rebuilt from what the ledgers say happened
  2. pull      verified postings from hunter's role files (status open, first-party source, track +
               seat gates, score >= 70, not applied, not past close)
  3. packet    per posting: the routed resume variant (cv_variant, set by cv_route.py), the ATS hard
               gate on that PDF against the posting text, and hunter's reviewed cover letter. No
               packet yet -> a hunter packet-mode request (dispatched live via spawn.py)
  4. door      a verified, never-touched contact at the firm from extro's CRM (one door per firm,
               no MD at a large firm). None -> an extro door request (dispatched live)
  5. outreach  Kenneth's Oct-20 shape, built only from the contact file + role file, written to the
               S&T auto-send pack. The transport (os/forge/st-autosend) does the send, 10/day, paced,
               and re-checks every rule at send time. Non-S&T lanes go to a manual list
  6. apply     submit where no account and no CAPTCHA stand in the way; everything else goes to
               the one-click queue with the packet inline
  7. star      STAR behavioral questions for the role onto belfort's deck (track st-interview)
  8. offers    a negotiation card (talking points + a counter draft) per role file at `status: offer`, and
               the plan's LinkedIn authority lines (READY post drafts, headline variants). Drafts only

--dry-run writes ONLY under os/career/autopilot/runs/<date>-dryrun/ (plus .eml previews under
%LOCALAPPDATA%/jarvis/career-autopilot/dryrun/<date>/eml/, outside the repo, and a held, never-sent copy of the
outreach pack so the transport's own `run.py check` can judge it). No ledger row, no deck card, no
CRM edit, no send, no submit, no dispatch. It prints exactly what a live run would send.

Honesty (not caution, so no flag turns it off): nothing is written about Kenneth that is not in
bin/resume/content.py, areas/career/profile.yml or the role file; class of 2029 is the only grad year;
no referral or relationship is claimed that the contact file doesn't record.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.message
import email.policy
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "bin" / "career"))
import queue_query as qq  # noqa: E402  why_excluded = the one scope rule (track + seat + score + date)
import apply_board as ab  # noqa: E402  parse_packet = the one packet parser

CFG_PATH = HERE / "autopilot.loop.json"
ROLES = REPO / "areas" / "career" / "roles"
POSTINGS = REPO / "areas" / "career" / "postings"
CONTACTS = REPO / "areas" / "network" / "contacts"
OUTBOX = REPO / "areas" / "network" / "outbox"
OUTCOMES = REPO / "areas" / "network" / "learning" / "outcomes.jsonl"
DECK_DIR = REPO / "areas" / "learning" / "playground"
BANK = REPO / "os" / "career" / "interview-lab" / "bank.json"
WORKBOOK = REPO / "os" / "career" / "interview-lab" / "workbook.json"
CONTENT = REPO / "bin" / "resume" / "content.py"
PROFILE = REPO / "areas" / "career" / "profile.yml"
ATS = REPO / "bin" / "resume" / "ats_check.py"
ST_RUN = REPO / "os" / "forge" / "st-autosend" / "run.py"
RESUME_DIR = Path(r"C:\Users\lionelke\Downloads\resume-2026-08")
STATE_DIR = Path(os.environ.get("LOCALAPPDATA") or str(Path.home())) / "jarvis" / "career-autopilot"
LEDGER = STATE_DIR / "ledger.jsonl"
STATE = STATE_DIR / "state.json"
GRAD_YEAR = "2029"
TRACK = "st-interview"
NL = "\n"


# ------------------------------------------------------------------ basics

def today_et() -> dt.date:
    return ab.today_et()


def rel(p) -> str:
    try:
        return str(Path(p).resolve().relative_to(REPO)).replace("\\", "/")
    except Exception:  # noqa: BLE001
        return str(p)


def load_cfg() -> dict:
    return json.loads(CFG_PATH.read_text(encoding="utf-8-sig"))


def read(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8-sig", errors="replace")
    except FileNotFoundError:
        return ""


def ledger_rows() -> list[dict]:
    out = []
    for ln in read(LEDGER).splitlines():
        try:
            out.append(json.loads(ln))
        except Exception:  # noqa: BLE001
            continue
    return out


def ledger_append(rows: list[dict]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + NL)


def stable_pick(options: list[str], key: str) -> str:
    return options[int(hashlib.sha256(key.encode()).hexdigest(), 16) % len(options)]


# ------------------------------------------------------------------ Kenneth's record (the only source)

def load_content():
    spec = importlib.util.spec_from_file_location("resume_content", CONTENT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # content.py is pure data
    return mod


def _flatten(v, out: list[str]) -> None:
    if isinstance(v, str):
        out.append(v)
    elif isinstance(v, (int, float)) and not isinstance(v, bool):
        out.append(str(v))
    elif isinstance(v, dict):
        for x in v.values():
            _flatten(x, out)
    elif isinstance(v, (list, tuple, set)):
        for x in v:
            _flatten(x, out)


def record_source(content) -> str:
    """Kenneth's record as DATA VALUES only. content.py's comments still hold rejected values (a 3.8
    'expected' GPA, superseded counts), so the raw file text must never be the trace source (verifier #4)."""
    out: list[str] = []
    for k in dir(content):
        if not k.startswith("_"):
            _flatten(getattr(content, k), out)
    prof = [re.sub(r"\s+#.*$", "", ln) for ln in read(PROFILE).splitlines() if not ln.lstrip().startswith("#")]
    return NL.join(out) + NL + NL.join(prof)


def class_standing(today: dt.date) -> str:
    """Year in school from the class-of-2029 grad year, recomputed every fall (profile.yml says so)."""
    ay_end = today.year + (1 if today.month >= 8 else 0)  # academic year Aug-May ends in ay_end
    left = int(GRAD_YEAR) - ay_end                         # 2029 grad: 2026-27 (ends 2027) -> 2 left -> sophomore
    return {3: "freshman", 2: "sophomore", 1: "junior", 0: "senior"}.get(left, "student")


def profile_value(dotted: str) -> str:
    """Tiny reader for areas/career/profile.yml scalars (section.key). No YAML dependency."""
    sect, key = dotted.split(".", 1)
    cur = None
    for ln in read(PROFILE).splitlines():
        if re.match(r"^[A-Za-z_]+:\s*$", ln):
            cur = ln.split(":")[0]
            continue
        m = re.match(r"^\s{2}([A-Za-z_]+):\s*(.*?)\s*(?:#.*)?$", ln)
        if cur == sect and m and m.group(1) == key:
            return m.group(2).strip().strip("\"'")
    return ""


STORY_PREF = {
    "failure": r"\bloss\b|lost|falsif|fail|rebuilt|replac",
    "risk": r"founded|launch|bet|own",
    "leadership": r"officer|president|oversee|co-vice|lead|organiz",
    "team": r"team|group|alongside|with the|mentor",
    "pressure": r"deadline|week|day|advanced|screened",
    "persuade": r"closed|pitch|present|sponsor|partner|outreach",
    "build": r"built|shipped|founded",
    "decision": r"screen|prioritiz|weigh|advanced|thesis",
    "integrity": r"invoice|payable|compliance|reconcil",
}


def entry_story(content, key: str, comp: str = "") -> tuple[str, str]:
    """(header line, the best-fitting bullet) for a content.py entry, verbatim."""
    head = getattr(content, key, None)
    bul = getattr(content, key + "_B", None)
    h = ""
    if isinstance(head, dict):
        h = " | ".join(x for x in (head.get("left", ""), head.get("sub", ""), head.get("right", "")) if x)
    lst: list[str] = []
    if isinstance(bul, dict):
        for k in ("full", "deep", "short"):
            if bul.get(k):
                lst = list(bul[k])
                break
        if not lst:
            lst = next((list(v) for v in bul.values() if isinstance(v, list) and v), [])
    elif isinstance(bul, list):
        lst = list(bul)
    lst = [x for x in lst if isinstance(x, str)]
    pref = STORY_PREF.get(comp)
    best = next((x for x in lst if pref and re.search(pref, x, re.I)), lst[0] if lst else "")
    return h, best


NUM_RE = re.compile(r"\$?\d+(?:,\d{3})*(?:\.\d+)?\s?(?:%|\+|[kKmMbB]\b|million|billion)?")


def _numnorm(s: str) -> str:
    return re.sub(r"(?<=\d),(?=\d{3})", "", s)


def honesty_problems(text: str, sources: str, contact_fm: dict | None = None) -> list[str]:
    """Hard honesty floor. sources = the record text the claim must trace to."""
    probs = []
    low = text.lower()
    for m in re.finditer(r"\b(?:class of|graduat\w*(?: in)?|expected(?: graduation)?(?: in)?)\s+"
                         r"(?:(?:may|june|december|spring|fall|winter)\s+)?'?(\d{2,4})\b", low):
        y = m.group(1)
        if y not in (GRAD_YEAR, GRAD_YEAR[2:]):
            probs.append(f"grad year {y!r} is not {GRAD_YEAR}: {m.group(0)!r}")
    rel_claims = re.findall(r"\b(?:referred (?:me|by|you)|referral from|recommended (?:me|that i|i reach out|reaching out|"
                            r"(?:that )?i (?:reach|write|email|contact))|suggested (?:i|that i|reaching|writing|emailing) |"
                            r"mutual (?:friend|connection)|we met|we spoke|as we discussed|following up on our|"
                            r"great (?:meeting|chatting|talking|seeing|to see|connecting)|good (?:seeing|meeting|to see)|"
                            r"you (?:told|mentioned to) me|mentioned (?:you|that you)|passed (?:along|on) your|"
                            r"gave me your|pointed me|put me in touch|introduced (?:me|us)|our (?:call|conversation|chat))", low)
    if rel_claims:
        on_file = bool(contact_fm) and str(contact_fm.get("how_met", "")).strip() in ("referral", "event", "mutual") \
            and bool(str(contact_fm.get("first_touch", "")).strip())
        if not on_file:
            probs.append(f"claims a relationship/referral the CRM does not record: {sorted(set(rel_claims))}")
    # Year in school: only the computed standing is true (ultron RG4-P2-3: "freshman" / "first-year" passed).
    want = class_standing(today_et())
    for w in re.findall(r"\b(?:i'?m|i am)\s+(?:now\s+|currently\s+)?an?\s+(freshman|sophomore|junior|senior|first[- ]year|second[- ]year|"
                        r"third[- ]year|fourth[- ]year)\b", low):
        if w != want:
            probs.append(f"says {w!r}; Kenneth is a {want} this year (class of {GRAD_YEAR})")
    # Numbers trace as WHOLE tokens (checker: "70+" sat inside "970+" and passed as a substring).
    src_nums = {_numkey(t) for t in NUM_RE.findall(re.sub(r"(\d)\s+(%|million|billion)", r"\1\2", _numnorm(sources).lower()))}
    for tok in NUM_RE.findall(text):
        t = _numkey(tok)
        if re.fullmatch(r"\d", t) or re.fullmatch(r"20[2-3]\d", t):
            continue  # a bare single digit or a year carries no claim on its own
        if t not in src_nums and t.rstrip("+") not in {s.rstrip("+") for s in src_nums}:
            probs.append(f"number {tok.strip()!r} does not trace to the record or the role file")
    return probs


def _numkey(tok: str) -> str:
    return re.sub(r"\s+", "", _numnorm(tok).lower()).rstrip(".,").lstrip("$")


# ------------------------------------------------------------------ hunter's board

def role_text_without_packet(text: str) -> str:
    out = re.sub(r"^## Packet[^\n]*\n.*?(?=^## (?!#)|\Z)", "", text, flags=re.S | re.M)
    return re.sub(r"^## Log[^\n]*\n.*?(?=^## (?!#)|\Z)", "", out, flags=re.S | re.M)


def pull(cfg: dict, today: dt.date, only: str | None) -> tuple[list[dict], dict]:
    """Verified postings that pass the board's own scope rules. Returns (rows, counts)."""
    roles = qq.load()
    rows, counts = [], {"roles": len(roles)}
    for r in roles:
        if only and r["_slug"] != only:
            continue
        why = qq.why_excluded(r)
        undated = bool(why and why.startswith("closes=") and "not a date" in why)
        if why and not (undated and cfg["pull"]["include_undated"]):
            counts[why.split("=")[0].split(" ")[0]] = counts.get(why.split("=")[0].split(" ")[0], 0) + 1
            continue
        if r["_score"] < cfg["pull"]["min_score"]:
            counts["score"] = counts.get("score", 0) + 1
            continue
        if str(r.get("applied", "")).strip():
            counts["applied"] = counts.get("applied", 0) + 1
            continue
        text = read(r["_path"])
        if "source_urls:" not in text or not re.search(r"source_urls:\s*\n\s*-\s*https?://", text):
            counts["no_first_party_source"] = counts.get("no_first_party_source", 0) + 1
            continue
        r["_text"] = text
        r["_undated"] = undated
        rows.append(r)
    far = dt.date(2100, 1, 1)
    rows.sort(key=lambda r: (r["_closes"] or far, -r["_score"]))
    counts["eligible"] = len(rows)
    return rows, counts


def short_employer(emp: str) -> str:
    e = re.sub(r"\s*\(.*?\)", "", emp or "").strip().strip("\"'")
    e = re.split(r",| - | — ", e)[0]
    for _ in range(3):
        e = re.sub(r"\s*(?:\b(?:Inc|LLC|L\.P|LP|Ltd|Co|Corp|Corporation|Incorporated|Group|Holdings|Investment Group|"
                   r"Markets|Securities|Asset Management|Management|Partners)\.?|&)$", "", e, flags=re.I).strip()
    return e or emp


def short_role(role: str) -> str:
    r = re.sub(r"\s*\(.*?\)", "", (role or "").strip().strip("\"'"))
    r = re.sub(r"\s+-\s+.*$", "", r)
    r = re.sub(r"\b(Summer|Winter|Fall|Spring)?\s*20\d\d\b", "", r).strip(" -,:")
    return re.sub(r"\s{2,}", " ", r)


def resume_pdf(r: dict, meta: dict) -> Path | None:
    for cand in (meta.get("cv_path") or "",
                 str(RESUME_DIR / f"Lionel, Kenneth Resume - {str(r.get('cv_variant', '')).strip()}.pdf")):
        if cand and Path(cand).exists():
            return Path(cand)
    return None


def cover_letter_pdf(r: dict) -> str:
    """The built letter PDF (os/career/cover-letters/build_pdf.py names it by firm, plus the seat when a
    firm has two). Ambiguous = none: attaching the wrong seat's letter is worse than attaching none."""
    named = re.findall(r"Lionel, Kenneth Cover Letter - [^`*\n]+?\.pdf", r.get("_text", ""))
    named = sorted({n for n in named if (RESUME_DIR / n).exists()})
    if len(named) == 1:  # the packet names its own letter: authoritative
        return str(RESUME_DIR / named[0])
    toks = firm_tokens(short_employer(r.get("employer", "")))
    if not toks:
        return ""
    hits = [p for p in RESUME_DIR.glob("Lionel, Kenneth Cover Letter - *.pdf")
            if firm_tokens(p.stem.split(" - ", 1)[-1])[:1] == toks[:1]]
    if len(hits) > 1:
        role = str(r.get("role", "")).lower() + " " + r.get("_slug", "")
        hits = [p for p in hits if all(w in role for w in
                                       re.findall(r"[a-z]{4,}", (re.search(r"\((.*?)\)", p.stem) or [None, ""])[1].lower())
                                       if w not in ("and", "capital"))
                and re.search(r"\(", p.stem)]
    return str(hits[0]) if len(hits) == 1 else ""


def posting_txt(slug: str, d: Path | None = None) -> Path | None:
    """The posting text on disk for a role. Only a TRAILING term suffix (-2027, -s2027) is dropped for the fuzzy
    match: the old `-20dd.*` cut "rbc-2028-capital-markets-..." down to "rbc" and scored the 2028 S&T page against
    the 2027 Delaware origination posting (OUTCRY, 2026-11-20)."""
    d = d or POSTINGS
    p = d / f"{slug}.txt"
    if p.exists():
        return p
    stem = re.sub(r"-s?20\d\d$", "", slug)
    hits = set(d.glob(slug + "-*.txt"))  # the same slug plus a suffix, e.g. a dated snapshot
    if stem != slug:
        hits |= set(d.glob(stem + "*.txt"))
    hits = sorted(hits)
    return hits[0] if len(hits) == 1 else None


def run_ats(pdf: Path, txt: Path | None) -> dict:
    cmd = [sys.executable, "-I", str(ATS), "--cv", str(pdf), "--json"]
    if txt:
        cmd += ["--posting", str(txt)]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=90, cwd=str(REPO))
        d = json.loads(p.stdout)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"ats_check did not run: {exc!r}"}
    hard_fail = [h["check"] for h in d.get("hard", []) if not h.get("ok")]
    kw = d.get("keywords") or {}
    missing = [k[0] if isinstance(k, (list, tuple)) else str(k) for k in (kw.get("missing") or [])]
    return {"ok": not hard_fail, "hard_fail": hard_fail, "coverage_pct": kw.get("coverage_pct"),
            "missing": missing, "posting_text": bool(txt)}


def find_block(blocks: list[dict], *prefixes: str) -> dict | None:
    for b in blocks:
        t = b["title"].lower()
        if any(t.startswith(p) for p in prefixes):
            return b
    return None


def block_text(b: dict | None) -> str:
    if not b:
        return ""
    return "\n\n".join((f"{i['label']}\n{i['text']}" if i.get("label") else i["text"]) for i in b["items"]).strip()


META_PARA = re.compile(r"^(?:PLAYBOOK|§\s?8|pre-ship|checklist|reviewer|slop\b|word count|ats\b|note:|notes:|"
                       r"tailored resume|built |log\b|swap test|\(?\d+ words)", re.I)


def letter_only(text: str) -> str:
    """The pasteable letter: hunter's checklist / reviewer notes after it are not part of what gets sent."""
    keep = []
    for para in re.split(r"\n\s*\n", text.strip()):
        if META_PARA.search(para.strip()) or para.count("PASS") >= 2:
            break
        keep.append(para.strip())
    return "\n\n".join(keep).strip()


def reviewed_ok(v: str) -> str:
    """hunter.md requires a FRESH-CONTEXT reviewer pass. A self-review is recorded but doesn't count (checker #12)."""
    v = (v or "").strip()
    return "" if re.search(r"self[- ]review|not a fresh|no reviewer|by hunter itself", v, re.I) else v


def build_packet(r: dict, record_src: str) -> dict:
    blocks, meta = ab.parse_packet(r["_text"])
    pdf = resume_pdf(r, meta)
    txt = posting_txt(r["_slug"])
    letter = find_block(blocks, "cover letter", "statement of interest", "statement")
    answers = find_block(blocks, "short-answer bank")
    missing = find_block(blocks, "what's missing", "what is missing")
    pk = {"slug": r["_slug"], "employer": r.get("employer", ""), "role": r.get("role", ""),
          "lane": r.get("lane", ""), "closes": r.get("closes", ""), "score": r["_score"],
          "eligible": r.get("eligible", ""), "apply_url": r.get("apply_url", ""),
          "packet": str(r.get("packet", "")).strip(), "reviewed": reviewed_ok(str(r.get("reviewed", ""))),
          "cv_variant": r.get("cv_variant", ""), "resume_pdf": str(pdf) if pdf else "",
          "posting_txt": rel(txt) if txt else "", "time_to_submit": meta.get("time_to_submit", ""),
          "blocks": blocks, "cover_letter": letter_only(block_text(letter)), "short_answers": answers,
          "missing": [i["text"] for i in (missing or {}).get("items", [])]}
    pk["cover_letter_pdf"] = cover_letter_pdf(r)
    problems = []
    if pk["packet"] != "drafted":
        problems.append("no packet yet (hunter packet mode)")
    elif not pk["cover_letter"] and not find_block(blocks, "email body"):
        pk["notes"] = ["no cover letter block (a short-answer / form packet)"]
    if not pk["reviewed"] and pk["packet"] == "drafted":
        problems.append("packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)")
    if not pdf:
        problems.append(f"resume PDF for cv_variant {r.get('cv_variant')!r} not found in {RESUME_DIR}")
        pk["ats"] = {"ok": False, "error": "no PDF"}
    else:
        pk["ats"] = run_ats(pdf, txt)
        if not pk["ats"].get("ok"):
            problems.append(f"ATS hard gate failed: {pk['ats'].get('hard_fail') or pk['ats'].get('error')}")
        rec_low = record_src.lower()
        pk["ats"]["supported_missing"] = [k for k in pk["ats"].get("missing", []) if k.lower() in rec_low][:8]
    if pk["cover_letter"]:
        src = record_src + NL + role_text_without_packet(r["_text"]) + NL + (read(txt) if txt else "")
        problems += [f"cover letter: {x}" for x in honesty_problems(pk["cover_letter"], src)]
    pk["problems"] = problems
    return pk


# ------------------------------------------------------------------ extro's CRM: the door

def parse_fm(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    out, key = {}, None
    for ln in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", ln)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val and val[0] in "\"'":
                q = val[0]
                j = val.find(q, 1)
                val = val[1:j] if j > 0 else val.strip(q)
            else:
                val = re.sub(r"\s+#.*$", "", val).strip()  # inline comment trap (OUTCRY 10-26)
            out[key] = val
        elif key and re.match(r"^\s*-\s+", ln):
            out.setdefault(key + "__list", []).append(re.sub(r"^\s*-\s+", "", ln).strip().strip("\"'"))
    return out


def load_contacts() -> list[dict]:
    out = []
    for p in sorted(CONTACTS.glob("*.md")):
        t = read(p)
        fm = parse_fm(t)
        if fm:
            fm["_slug"], fm["_text"] = p.stem, t
            out.append(fm)
    return out


STOP = {"the", "and", "of", "inc", "llc", "lp", "co", "corp", "group", "holdings", "company", "&", "l", "p",
        "ltd", "at"}


def firm_tokens(s: str) -> list[str]:
    s = re.sub(r"\(.*?\)", " ", (s or "").lower())
    return [t for t in re.findall(r"[a-z0-9]+", s.replace(".", "")) if t not in STOP]


# Words that never tell two firms apart: "Citadel" = "Citadel Securities", "Loop" = "Loop Capital Markets".
GENERIC_FIRM = {"capital", "markets", "partners", "management", "advisors", "advisers", "financial", "investments",
                "investment", "securities", "trading", "asset", "global", "international", "usa", "us", "america",
                "americas", "na", "plc", "sa", "ag", "nv", "se", "corporation", "incorporated", "limited"}


def same_firm(employer: str, firm: str, aliases: dict) -> bool:
    """Same firm only when one name opens the other. Sharing a first word is NOT enough (verifier #2):
    Hudson River Trading != Hudson Bay Capital, Bessemer Venture Partners != Bessemer Trust,
    State Street != State of New Jersey, University of Chicago != University of Miami."""
    ta, tb = firm_tokens(employer), firm_tokens(firm)
    if not ta or not tb:
        return False
    a, b = " ".join(ta), " ".join(tb)
    for names in aliases.values():
        ns = [" ".join(firm_tokens(n)) for n in names]  # same normalization as the names ("royal bank of canada")
        if any(n and re.search(rf"\b{re.escape(n)}\b", a) for n in ns) and \
           any(n and re.search(rf"\b{re.escape(n)}\b", b) for n in ns):
            return True
    if ta == tb:
        return True
    short, long_ = sorted((ta, tb), key=len)
    if long_[: len(short)] != short:
        return False
    if len(short) >= 2:
        return True  # "loop capital" opens "loop capital markets"
    return all(t in GENERIC_FIRM for t in long_[len(short):])  # "fox" = "fox"; "hudson" != "hudson river trading"


def outbox_claims(exclude: set[Path]) -> tuple[set[str], set[str]]:
    """Every contact id / address already sitting in any outbox draft: one owner per person."""
    ids, emails = set(), set()
    for p in OUTBOX.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in (".json", ".md") or any(x in p.parents for x in exclude):
            continue
        t = read(p)
        emails |= {e.lower() for e in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", t)}
        ids |= set(re.findall(r'"id"\s*:\s*"([a-z0-9-]+)"', t))
        if p.suffix.lower() == ".md":
            fm = parse_fm(t)
            if fm.get("id"):
                ids.add(fm["id"])
            ids.add(p.stem)
    return ids, emails


def outcome_rows() -> list[dict]:
    out = []
    for ln in read(OUTCOMES).splitlines():
        try:
            out.append(json.loads(ln))
        except Exception:  # noqa: BLE001
            continue
    return out


def door_problem(c: dict, claimed_ids: set, claimed_emails: set, touched: set) -> str | None:
    em = (c.get("email") or "").strip().lower()
    # Mirror the transport exactly (policy.check_message): email_status, when present, decides alone; older files
    # need channel_verified or a DATED email_verified ("true"/"first-party" would be queued and never sent).
    if "email_status" in c:
        verified = (c.get("email_status") or "").strip().lower() == "verified"
    else:
        verified = c.get("channel_verified") == "verified" or bool(_date(c.get("email_verified")))
    if not em or not verified:
        return "no verified email"
    if (c.get("email_pattern") or "").strip().lower() == em:
        return "address is the pattern guess"
    for k in ("first_touch", "first_touch_mailbox", "blocked_by", "hold_claim", "email_bounced", "email_dead"):
        if str(c.get(k, "")).strip():
            return f"{k} set"
    if not str(c.get("status", "")).lower().startswith("cold"):
        return f"status {c.get('status')!r} (first touch goes to cold only)"
    if c["_slug"] in touched or em in touched:
        return "already touched (outcomes / autopilot ledger)"
    if c["_slug"] in claimed_ids or em in claimed_emails:
        return "already drafted in another outbox pack (one owner per person)"
    tier = (c.get("tier") or "").lower()
    small = (c.get("size_tier") in ("A", "B")) or str(c.get("campaign", "")).startswith("small-firm")
    if tier == "md" and not small:
        return "MD at a large firm (md gate: Kenneth's call)"
    return None


TIER_RANK = {"recruiter": 0, "campus": 0, "analyst": 1, "associate": 1, "junior": 1, "vp": 2, "director": 2,
             "md_small_firm": 3, "md": 3}


def pick_door(pk: dict, contacts: list[dict], aliases: dict, claimed_ids, claimed_emails, touched) -> tuple[dict | None, list[str]]:
    seen, cands = [], []
    pk["linkedin_doors"] = []
    for c in contacts:
        if not same_firm(pk["employer"], c.get("firm", "") or c.get("role", "").split("@")[-1], aliases):
            continue
        why = door_problem(c, claimed_ids, claimed_emails, touched)
        seen.append(f"{c['_slug']}: {why or 'OK'}")
        if not why:
            cands.append(c)
        elif why == "no verified email" and (c.get("channel") or "").lower() == "linkedin" \
                and not any(str(c.get(k, "")).strip() for k in ("first_touch", "blocked_by", "hold_claim")) \
                and str(c.get("status", "")).lower().startswith("cold"):
            pk["linkedin_doors"].append(c["_slug"])  # Kenneth sends LinkedIn by hand; never automated
    cands.sort(key=lambda c: (TIER_RANK.get((c.get("tier") or "").lower(), 2), c["_slug"]))
    return (cands[0] if cands else None), seen


# ------------------------------------------------------------------ the outreach (Oct-20 shape, transport-compatible)

# The template composer is gone (verifier #1 and #7): it pasted CRM notes in as job titles, claimed "<firm>'s site
# lists you" off any URL containing a firm word, and its fixed lines failed the transport's anti-template checks.
# extro now writes each first touch from the contact file's own fact sections (os/forge/st-autosend/policy.py
# personal_anchors: two recipient-specific anchors or a verbatim 5-word fact phrase). The autopilot only gates
# what extro wrote and queues it; the transport re-checks everything at send time.

def identity_line(today: dt.date) -> str:
    return f"I'm a {class_standing(today)} at Seton Hall studying Mathematical Finance."


def load_drafts(path: Path) -> dict[str, dict]:
    """extro's written first touches, keyed by contact slug. Malformed items are skipped, never repaired."""
    try:
        items = json.loads(read(path) or "[]")
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for d in items if isinstance(items, list) else []:
        if isinstance(d, dict) and d.get("id") and d.get("subject") and d.get("body"):
            out[str(d["id"])] = d
    return out


def outreach_from_draft(d: dict, c: dict, pk: dict) -> dict:
    return {"id": c["_slug"], "to": c["email"].strip(), "subject": str(d["subject"]).strip(),
            "body": str(d["body"]).strip(), "kind": "first", "lane": c.get("network", ""),
            "email_status": "verified", "tier": c.get("tier", ""), "campaign": "career-autopilot",
            "role_slug": pk["slug"], "role": pk["role"], "employer": pk["employer"], "written_by": "extro",
            "written": d.get("written", "")}


NOTE_MARKS = re.compile(r"\((?:bio|via|source|per|brokercheck|linkedin|crm|series)\b|\bbrokercheck\b|\bvia (?:aol|bi|"
                        r"linkedin|efinancial)|\b20\d\d-\d\d-\d\d\b|site lists you|listed as|\bcrm\b|\bseries \d+\b", re.I)


def _dirty_role(role: str) -> bool:
    return bool(re.search(r"[();:]|\bvia\b|\bbio\b|20\d\d-\d\d|brokercheck|series \d", role or "", re.I))


def first_names(c: dict) -> set[str]:
    names = {(c.get("name") or "").split()[0].lower()} if (c.get("name") or "").split() else set()
    for k in ("goes_by", "nickname", "first_name", "preferred_name"):
        if str(c.get(k) or "").strip():
            names.add(str(c[k]).split()[0].lower())
    return {n.strip(".,") for n in names if n}


def local_outreach_checks(m: dict, c: dict, record_src: str = "") -> list[str]:
    """The cheap subset of the transport's rules, so the report says why before the transport does. Also the
    recipient-truth checks the transport doesn't have (checker 11-18: a wrong greeting name and CRM-note text
    both passed every transport gate)."""
    probs = honesty_problems(m["body"], c.get("_text", "") + NL + record_src, c)
    g = re.match(r"\s*(?:hi|hello|dear)\s+([A-Za-z][A-Za-z'.-]*)\s*,", m["body"], re.I)
    if not g:
        probs.append("body does not open with 'Hi <first name>,'")
    elif g.group(1).lower().strip(".") not in first_names(c):
        probs.append(f"greeting names {g.group(1)!r}, but the contact file's name is {c.get('name')!r}")
    if "@" in m["subject"] or re.search(r"https?://", m["body"]):
        probs.append("subject has an address or the body has a link")
    if NOTE_MARKS.search(m["body"]):
        probs.append(f"body carries CRM-note text ({NOTE_MARKS.search(m['body']).group(0)!r}), not a sentence about the person")
    role = (c.get("role") or "").split(" @ ")[0]
    if _dirty_role(role):
        w = re.findall(r"[a-z0-9']+", role.lower())
        body_w = " ".join(re.findall(r"[a-z0-9']+", m["body"].lower()))
        if any(" ".join(w[i:i + 4]) in body_w for i in range(max(0, len(w) - 3))):
            probs.append("body copies the contact's `role:` field, which holds CRM notes")
    words = len(re.findall(r"[A-Za-z0-9'$%.-]+", NL.join(m["body"].split(NL)[1:-1])))
    if words > 100:
        probs.append(f"body is {words} words (max 100)")
    if len(re.findall(r"\bkenneth\b", (m["subject"] + NL + m["body"]).lower())):
        probs.append("body names Kenneth (the mailbox signature adds it; two = refused)")
    if len(m["subject"].split()) > 7 or ":" in m["subject"]:
        probs.append("subject over 7 words or has a colon")
    return probs


def transport_check(pack: Path) -> str:
    """The transport's own read-only verdict (`run.py check` is the only st-autosend verb a script may call)."""
    try:
        p = subprocess.run([sys.executable, str(ST_RUN), "check", "--queue", rel(pack)], capture_output=True,
                           text=True, encoding="utf-8", timeout=300, cwd=str(REPO))
        return (p.stdout + (NL + p.stderr if p.stderr.strip() else "")).strip()
    except Exception as exc:  # noqa: BLE001
        return f"run.py check did not run: {exc!r}"


# ------------------------------------------------------------------ apply: submit what can be, queue the rest

PLATFORMS = [
    ("email", r"^mailto:", "email"),
    ("linkedin", r"linkedin\.com", "never: LinkedIn is never automated (CLAUDE.md §6 account risk)"),
    ("google-form", r"docs\.google\.com/forms|forms\.gle", "form"),
    ("ms-forms", r"forms\.office\.com|forms\.cloud\.microsoft", "account: Microsoft Forms sign-in"),
    ("workday", r"myworkdayjobs\.com|\.workday\.com|myworkdaysite", "account: Workday requires a candidate account"),
    ("oracle", r"oraclecloud\.com", "account: Oracle Recruiting Cloud requires a candidate account"),
    ("successfactors", r"successfactors|jobs\.sap\.com", "account: SuccessFactors requires a candidate account"),
    ("taleo", r"taleo\.net", "account: Taleo requires a candidate account"),
    ("icims", r"icims\.com", "account: iCIMS requires a candidate account"),
    ("oleeo", r"tal\.net|oleeo", "account + bot check: Oleeo/tal.net (ALTCHA 'Quick Check' seen 10-27, never bypassed)"),
    ("paycor", r"paycor\.com", "account: Paycor Recruiting requires a candidate profile"),
    ("brassring", r"brassring|kenexa", "account: BrassRing requires a candidate account"),
    ("avature", r"avature\.net", "account: Avature requires a candidate account"),
    ("greenhouse", r"greenhouse\.io", "captcha: Greenhouse job boards guard submit with reCAPTCHA (platform rule, not probed per posting)"),
    ("ashby", r"ashbyhq\.com", "captcha: Ashby guards submit with reCAPTCHA (platform rule, not probed per posting)"),
    ("lever", r"lever\.co", "captcha: Lever guards submit with hCaptcha (platform rule, not probed per posting)"),
    ("workable", r"workable\.com", "no adapter: Workable form (CAPTCHA status unverified)"),
    ("smartrecruiters", r"smartrecruiters\.com", "no adapter: SmartRecruiters (account/CAPTCHA status unverified)"),
    ("formassembly", r"tfaforms\.net|formassembly", "no adapter: FormAssembly form (field map not built; CAPTCHA status unverified)"),
    ("typeform", r"typeform\.com", "no adapter: Typeform runs in JS with no public submit endpoint"),
]


def platform(url: str) -> tuple[str, str]:
    u = (url or "").strip().strip("\"'")
    for name, pat, route in PLATFORMS:
        if re.search(pat, u, re.I):
            return name, route
    host = re.sub(r"^https?://", "", u).split("/")[0] or "(none)"
    return f"custom:{host}", "no adapter: custom portal (account/CAPTCHA status unknown, so it is not automated)"


def email_application(pk: dict, r: dict, outdir: Path) -> dict:
    """Build the email application as a ready .eml draft (X-Unsent: 1 opens as a compose window)."""
    blocks = pk["blocks"]
    where = block_text(find_block(blocks, "where to apply"))
    body = block_text(find_block(blocks, "email body"))
    to = re.sub(r"^mailto:", "", pk["apply_url"].strip().strip("\"'")).split("?")[0]
    m = re.search(r"\|\s*Subject\s*\|\s*(.+?)\s*\|", r["_text"])
    subject = m.group(1).strip() if m else f"{short_role(pk['role'])} application, Seton Hall Mathematical Finance"
    attach = [p for p in (pk["resume_pdf"], pk["cover_letter_pdf"]) if p]
    if not body:
        body = "Hello,\n\nMy resume and cover letter are attached.\n\nThank you,"
    msg = email.message.EmailMessage(policy=email.policy.SMTP)
    msg["To"] = to
    msg["Subject"] = subject
    msg["X-Unsent"] = "1"
    msg.set_content(body)
    for a in attach:
        data = Path(a).read_bytes()
        msg.add_attachment(data, maintype="application", subtype="pdf", filename=Path(a).name)
    outdir.mkdir(parents=True, exist_ok=True)
    eml = outdir / f"{pk['slug']}.eml"
    eml.write_bytes(bytes(msg))
    return {"to": to, "subject": subject, "body": body, "attachments": attach, "eml": rel(eml), "where": where[:300]}


def probe_google_form(url: str, ua: str) -> dict:
    """GET the public form (no personal data in the request) and read its question list."""
    u = url.strip().strip("\"'")
    try:
        req = urllib.request.Request(u, headers={"User-Agent": ua})
        with urllib.request.urlopen(req, timeout=20) as resp:
            final = resp.geturl()
            page = resp.read(3_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            return {"ok": False, "why": f"form requires a Google sign-in (HTTP {exc.code} to an anonymous read)"}
        return {"ok": False, "why": f"fetch failed: HTTP {exc.code}"}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "why": f"fetch failed: {exc!r}"}
    if "accounts.google.com" in final or "ServiceLogin" in final:
        return {"ok": False, "why": "form requires a Google sign-in"}
    m = re.search(r"FB_PUBLIC_LOAD_DATA_\s*=\s*(.*?);\s*</script>", page, re.S)
    if not m:
        return {"ok": False, "why": "form data not readable (no FB_PUBLIC_LOAD_DATA_)"}
    try:
        data = json.loads(m.group(1))
        items = data[1][1] or []
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "why": f"form data unparseable: {exc!r}"}
    qs = []
    for it in items:
        try:
            title, typ = it[1], it[3]
            if typ in (6, 8, 11, 12):  # text/section/image/video blocks
                continue
            for sub in (it[4] or []):
                opts = [o[0] for o in (sub[1] or []) if o and o[0]]
                qs.append({"title": title or "", "type": typ, "entry": sub[0], "required": bool(sub[2]), "options": opts})
        except Exception:  # noqa: BLE001
            continue
    collects_email = False
    try:
        collects_email = bool(data[1][10][6]) and data[1][10][6] != 0
    except Exception:  # noqa: BLE001
        pass
    action = re.sub(r"/viewform.*$", "/formResponse", final.split("?")[0])
    return {"ok": True, "questions": qs, "action": action, "collects_email": collects_email,
            "file_upload": any(q["type"] == 13 for q in qs)}


def _lbl(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()


def form_answers(pk: dict) -> dict:
    """Exact-label answers only: Kenneth's profile + the packet's short-answer bank. Nothing inferred."""
    full = profile_value("identity.full_name")
    ans = {
        "name": full, "full name": full, "your name": full,
        "first name": profile_value("identity.first_name"), "last name": profile_value("identity.last_name"),
        "email": profile_value("identity.email"), "email address": profile_value("identity.email"),
        "school": profile_value("education.school"), "university": profile_value("education.school"),
        "college": profile_value("education.school"), "school university": profile_value("education.school"),
        "major": profile_value("education.major"), "graduation year": GRAD_YEAR,
        "expected graduation year": GRAD_YEAR, "class year": GRAD_YEAR, "year of graduation": GRAD_YEAR,
        "linkedin": profile_value("identity.linkedin"), "linkedin url": profile_value("identity.linkedin"),
        "linkedin profile": profile_value("identity.linkedin"),
    }
    for i in (pk.get("short_answers") or {}).get("items", []):
        if i.get("label"):
            ans[_lbl(i["label"])] = i["text"]
    return {_lbl(k): v for k, v in ans.items() if v and v != "ASK_KENNETH"}


def plan_form(pk: dict, probe: dict) -> dict:
    if not probe.get("ok"):
        return {"submittable": False, "why": probe.get("why")}
    if probe["file_upload"]:
        return {"submittable": False, "why": "form has a file upload (needs a Google sign-in)"}
    ans, payload, unmapped = form_answers(pk), {}, []
    for q in probe["questions"]:
        v = ans.get(_lbl(q["title"]))
        if v is None or (q["options"] and v not in q["options"]):
            if q["required"]:
                unmapped.append(q["title"])
            continue
        payload[f"entry.{q['entry']}"] = v
    if probe["collects_email"]:
        if ans.get("email"):
            payload["emailAddress"] = ans["email"]
        else:
            unmapped.append("(form collects respondent email)")
    if unmapped:
        return {"submittable": False, "why": f"{len(unmapped)} required field(s) have no exact answer on file",
                "unmapped": unmapped[:12], "payload_preview_fields": sorted(payload)}
    if not payload:
        return {"submittable": False, "why": "no field mapped"}
    return {"submittable": True, "action": probe["action"], "payload": payload}


def submit_form(plan: dict, ua: str) -> str:
    data = urllib.parse.urlencode(plan["payload"]).encode()
    req = urllib.request.Request(plan["action"], data=data, headers={"User-Agent": ua})
    with urllib.request.urlopen(req, timeout=30) as resp:
        page = resp.read(400_000).decode("utf-8", "replace")
        return "submitted" if resp.status == 200 and "freebirdFormviewerViewResponseConfirmationMessage" in page \
            else f"HTTP {resp.status}, no confirmation text"


# ------------------------------------------------------------------ STAR cards for belfort's deck

COMPETENCY = [
    ("team", r"\bteam|collaborat|cross-functional"),
    ("leadership", r"\blead(?:ership|er)?\b|initiative|ownership|self-starter"),
    ("pressure", r"fast-paced|pressure|deadline|time-sensitive|dynamic environment"),
    ("persuade", r"\bclient|customer|relationship|sales\b|communicat"),
    ("build", r"entrepreneur|build|startup|innovat|creativ"),
    ("risk", r"\brisk\b|trading|markets?\b"),
    ("decision", r"analyt|quantitative|data|decision|problem[- ]solv"),
    ("integrity", r"integrity|ethic|compliance|confidential"),
]
COMP_Q = {
    "failure": "Tell me about a time you failed. What did you learn from it?",
    "risk": "Can you tell me about a time when you took a risk?",
    "team": "Tell me about dealing with a difficult team member?",
    "leadership": "Tell me about a leadership experience.",
    "pressure": "How do you handle high-pressure situations?",
    "persuade": "Tell me about a time that you persuaded someone of your POV?",
    "build": "Tell me about a time you turned an idea into reality?",
    "decision": "Tell me about a time you had to make a quick decision with incomplete information - what happened?",
    "integrity": "Tell me about a time when you did the right thing, even when it was difficult.",
}


def qid(text: str) -> str:
    """lib/stDesk.mjs qid(): whitespace- and case-insensitive sha1, 10 hex."""
    norm = re.sub(r"\s+", " ", str(text or "").strip().lower())
    return "st-" + hashlib.sha1(norm.encode("utf-8")).hexdigest()[:10]


def star_cards(pk: dict, posting_text: str, content, cfg: dict, bank: list[dict], wb: list[dict], today: dt.date) -> list[dict]:
    hay = (posting_text or "") + NL + pk["role"]
    hits = [k for k, pat in COMPETENCY if re.search(pat, hay, re.I)]
    order = ["failure"] + [k for k in hits if k != "failure"]
    bank_q = {b["q"]: b for b in bank}
    cards = []
    for comp in order[: cfg["caps"]["max_star_per_role"]]:
        q = COMP_Q[comp]
        b = bank_q.get(q, {})
        key = ""
        for n in b.get("in_workbook_bank") or []:
            w = next((x for x in wb if str(x.get("col")) == str(n)), None)
            if w and set(_lbl(w["question"]).split()) & set(_lbl(q).split()) - {"a", "you", "the", "me", "about", "tell", "time"}:
                key = f" Strong answer hits (workbook): {w.get('a_strong_answer_hits', '')}"
        stories = []
        for ent in cfg["story_map"].get(comp, []):
            h, first = entry_story(content, ent, comp)
            if h and first:
                stories.append(f"- {h}: \"{first}\"")
        a = (f"STAR, about 60 seconds: Situation (one line), Task (what you owned), Action (what YOU did), Result "
             f"(the measured change), then what you learned.{key}\nStories on your record that fit "
             f"({comp}); pick one you lived and use only the numbers printed here:\n" + NL.join(stories[:3]))
        cards.append(_card(q, a, pk, today, f"bank fit question, reported {b.get('sources', '?')} source(s)"))
    firm = short_employer(pk["employer"])
    why = f"Why are you interested in {firm} specifically?"
    a = (f"The bank's real question shape ('Why are you interested in Morgan Stanley specifically?'), aimed at {firm} "
         f"for the {short_role(pk['role'])}. Answer from the role file's 'Why this fits' (areas/career/roles/"
         f"{pk['slug']}.md) and the packet's 'why us' answer; it must fail the swap test with any other firm.")
    cards.append(_card(why, a, pk, today, "firm-specific fit question"))
    return cards


def _card(q: str, a: str, pk: dict, today: dt.date, why: str) -> dict:
    return {"id": qid(q), "track": TRACK, "skill": "why-st", "q": q, "a": a, "due": today.isoformat(),
            "reps": 0, "misses": 0, "ease": 2.5, "added": today.isoformat(), "source": "career-autopilot",
            "role": pk["slug"], "note": why}


def deck_add(cards: list[dict]) -> int:
    """Append new cards under deckStore.mjs's lock protocol (O_EXCL lock, read fresh, temp + rename)."""
    deck = DECK_DIR / "deck.jsonl"
    lock = Path(str(deck) + ".lock")
    t0 = time.time()
    while True:
        try:
            fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, f"{os.getpid()} {dt.datetime.now().isoformat()}\n".encode())
            os.close(fd)
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - lock.stat().st_mtime > 15:
                    lock.unlink()
                    continue
            except FileNotFoundError:
                continue
            if time.time() - t0 > 20:
                raise RuntimeError("deck.jsonl is locked")
            time.sleep(0.05)
    try:
        text = read(deck)
        have = set()
        for ln in text.splitlines():
            try:
                have.add(json.loads(ln).get("id"))
            except Exception:  # noqa: BLE001
                pass
        new = [c for c in cards if c["id"] not in have]
        if not new:
            return 0
        out = text.rstrip(NL) + NL + NL.join(json.dumps(c, ensure_ascii=False) for c in new) + NL
        tmp = Path(f"{deck}.tmp-{os.getpid()}")
        tmp.write_text(out, encoding="utf-8")
        for i in range(20):
            try:
                os.replace(tmp, deck)
                break
            except PermissionError:
                time.sleep(0.03 + i * 0.01)
        return len(new)
    finally:
        try:
            lock.unlink()
        except FileNotFoundError:
            pass


# ------------------------------------------------------------------ prompts 1+3 (LinkedIn authority) and 6 (offers)
# Added 2026-11-20 (OUTCRY) to cover the two of the post's seven prompts the 11-18 build left out. Both are
# drafts: Kenneth posts, edits his headline and sends every offer reply himself (LinkedIn is never automated,
# CLAUDE.md §6; the transport carries S&T first touches only).

POSTS = REPO / "os" / "career" / "posts"
HEADLINES = REPO / "os" / "career" / "linkedin" / "headline-variants.md"
OFFERS_DIR = HERE / "offers"
NEG_STORIES = ["WOW", "ACQ", "FOMC"]  # content.py entries with a measured result; bullets quoted verbatim


def _status(r: dict) -> str:
    return str(r.get("status", "")).strip().strip("\"'").lower()


def ready_posts(d: Path = POSTS) -> list[tuple[str, str]]:
    """(path, title) of LinkedIn post drafts whose Status line says READY and nothing has posted or retired."""
    out = []
    for f in sorted(d.glob("*.md")):
        head = read(f).splitlines()[:8]
        st = next((h for h in head if h.lower().startswith("status:")), "")
        if re.search(r"\bREADY\b", st) and not re.search(r"\b(?:POSTED|SUPERSEDED|RETIRED)\b", st, re.I):
            title = next((h.lstrip("#").strip() for h in head if h.startswith("# ")), f.stem)
            title = re.sub(r"^LinkedIn post:\s*", "", title, flags=re.I)
            out.append((rel(f), title))
    return out


def authority_lines(posts_dir: Path = POSTS, headlines: Path = HEADLINES) -> list[str]:
    posts = ready_posts(posts_dir)
    L = [f"- READY, not posted: {t} ({p}). Read its Status block first; some numbers need a same-day re-read."
         for p, t in posts] or ["- No post draft is READY in os/career/posts/."]
    if posts:
        L.append(f"- Pace: one post a week, so the {len(posts)} ready draft(s) cover the next {len(posts)} week(s). "
                 "Each post is a reason to message the people who engage with it.")
    L.append(f"- Headline: recruiter-facing variants at {rel(headlines)}; the live headline changes only when Kenneth "
             "picks one." if headlines.exists() else "- Headline: no variants drafted.")
    return L


MONEY_RE = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*([kK]\b)?(\s*(?:/|an?\s|per\s)\s*(?:hr|hour))?")


def money(text: str) -> list[tuple[float, str, str]]:
    """(value, 'hour'|'year', raw token) for each dollar figure, so hourly and annual pay never get compared."""
    out = []
    for m in MONEY_RE.finditer(text or ""):
        v = float(m.group(1).replace(",", "")) * (1000 if m.group(2) else 1)
        out.append((v, "hour" if m.group(3) or v < 500 else "year", m.group(0).strip()))
    return out


def negotiation_card(r: dict, text: str, record_src: str, today: dt.date, others: list[dict],
                     content=None) -> tuple[str, list[str]]:
    """Prompt 6: talking points + a counter draft for a role file at `status: offer`. Facts come only from the
    role file (offer_amount, offer_deadline, offer_contact, pay_note) and content.py. Never sent."""
    firm, role = short_employer(str(r.get("employer", ""))), short_role(str(r.get("role", "")))
    offer = money(str(r.get("offer_amount", "")))
    band = money(str(r.get("pay_note", "")) + " " + str(r.get("pay", "")))
    first = (str(r.get("offer_contact", "")).split() or ["there"])[0]
    bank_sa = str(r.get("track_class", "")).strip() == "st" or "summer analyst" in role.lower()
    top = None
    if not offer:
        kind = "amount"
    else:
        same = [b for b in band if b[1] == offer[0][1]]
        top = max(same, key=lambda b: b[0]) if same else None
        kind = "pay" if top and offer[0][0] < top[0] else "terms"
    L = [f"# Offer: {firm}, {role}", "",
         f"Built {today} by os/career/autopilot/autopilot.py from {rel(r['_path'])}. A draft: Kenneth sends any reply "
         "himself.", "",
         "## The facts on file", "",
         f"- Offer: {r.get('offer_amount') or 'not recorded (add offer_amount: to the role file)'}",
         f"- Respond by: {r.get('offer_deadline') or 'not recorded (add offer_deadline:)'}",
         f"- Posted pay: {r.get('pay_note') or r.get('pay') or 'none on file'}", "",
         "## The ask", ""]
    if kind == "amount":
        L.append("- Record the offer amount first. No number goes in a reply that isn't on file.")
    elif kind == "pay":
        L.append(f"- Ask for the top of the posted range, {top[2]}. Kenneth's rule (2026-11-02): inside the posted "
                 "band, at the top, never above.")
    elif band:
        L.append("- The offer already sits at or above the top of the posted range. Don't counter on base; ask about "
                 "the decision date, start date or housing instead.")
    else:
        L.append("- No posted range on file, so there's no sourced number to ask for. Ask what flexibility exists "
                 "on base or the decision date; don't name a figure.")
    if bank_sa:
        L.append("- Common practice, not verified for this firm: bank summer-analyst pay is set for the whole class, "
                 "so a pay counter rarely moves. A decision-date extension is the usual ask.")
    L += ["", "## Leverage on file", ""]
    lev = [o for o in others if o.get("_slug") != r.get("_slug")]
    L += [f"- {o.get('employer', '')}, {o.get('role', '')} (status {_status(o)}) [{o.get('_slug')}]" for o in lev] \
        or ["- None. Don't mention another process: no role file shows one at interview or offer."]
    L += ["", "## Talking points (his resume bullets, verbatim)", ""]
    for key in NEG_STORIES:
        h, b = entry_story(content, key, "persuade") if content is not None else ("", "")
        closed = (getattr(content, key + "_B", None) or {}).get("closed") if content is not None else None
        if isinstance(closed, list) and closed:
            b = closed[0]  # the measured sales result (Kenneth's stated $3M+) beats a process bullet here
        if h and b:
            L.append(f"- {h}: \"{b}\"")
    ask = (f"Before I sign, could you bring the base to {top[2]}, the top of the posted range?" if kind == "pay"
           else "Is there any flexibility on the decision date?")
    body = f"Hi {first},\n\nThank you for the offer for the {role} at {firm}. {ask}\n\nBest,\nKenneth"
    probs = honesty_problems(body, record_src + NL + text)
    L += ["", "## Counter draft" + (" (HELD: " + "; ".join(probs) + ")" if probs else ""), "",
          f"Subject: {role} offer", "", body, ""]
    return NL.join(L), probs


def offer_lines(allroles: list[dict], record_src: str, today: dt.date, outdir: Path, live: bool,
                content=None) -> list[str]:
    """Write a negotiation card per `status: offer` role. A live card Kenneth may have edited is never overwritten."""
    others = [o for o in allroles if _status(o) in ("offer", "interview")]
    L = []
    for r in (o for o in others if _status(o) == "offer"):
        path = outdir / f"{r['_slug']}.md"
        if not (live and path.exists()):
            card, _ = negotiation_card(r, read(r["_path"]), record_src, today, others, content)
            outdir.mkdir(parents=True, exist_ok=True)
            path.write_text(card, encoding="utf-8")
        L.append(f"- {r.get('employer', '')}, {r.get('role', '')}: respond by {r.get('offer_deadline') or 'unknown'}; "
                 f"card {rel(path)}")
    return L or ["- None on file. A card is drafted the day a role file reads `status: offer`."]


# ------------------------------------------------------------------ the 30-day plan

def plan_md(today: dt.date, start: dt.date, roles: list[dict], ledger: list[dict], queue_n: int, outs: list[dict],
            log_lines: list[str], doors_needed: int, packets_needed: int,
            authority: list[str] | None = None, offers: list[str] | None = None) -> str:
    day = (today - start).days + 1
    end = start + dt.timedelta(days=29)
    sent = [o for o in outs if o.get("sent_at")]
    replied = [o for o in sent if o.get("replied_at")]
    calls = [o for o in sent if o.get("call_booked_at")]
    rate = (len(replied) / len(sent)) if sent else 0.0
    auto_sent = [x for x in ledger if x.get("ev") == "OUTREACH_SENT"]
    queued = [x for x in ledger if x.get("ev") == "OUTREACH_QUEUED"]
    submitted = [x for x in ledger if x.get("ev") == "APPLY_SUBMITTED"]
    cards = [x for x in ledger if x.get("ev") == "STAR_ADDED"]
    weekdays_left = sum(1 for i in range(max(0, (end - today).days) + 1)
                        if (today + dt.timedelta(days=i)).weekday() < 5)
    cap_left = 10 * weekdays_left
    proj = round(rate * (len(auto_sent) + cap_left))
    soon = [r for r in roles if r["_closes"] and 0 <= (r["_closes"] - today).days <= 14]
    phase = ("Week 1: fill and fire. A packet for every verified posting, a verified door at every firm."
             if day <= 7 else
             "Week 2: volume. Every verified door gets its first touch through the transport (10 a weekday)."
             if day <= 14 else
             "Week 3: reps. STAR + desk cards daily on /interview; follow-ups drafted for every silent door."
             if day <= 21 else
             "Week 4: convert. Every reply becomes a booked call with a call card; queue cleared; next-cycle watch list.")
    L = [f"# 30-day S&T blueprint: day {day} of 30 ({start} to {end})", "",
         f"Rebuilt {today} by os/career/autopilot/autopilot.py from the ledgers. Edit the code, not this file.", "",
         "## The target", "",
         "An S&T seat. Two doors, per OUTCRY's record: a Summer 2027 trading internship at a firm of 500 or fewer "
         "(the founder or desk head can create the seat), and the Summer 2028 bank S&T Summer Analyst, whose "
         "recruiting opens early to mid 2027. Class of 2029; that is the only graduation year any document carries.", "",
         f"## Now: {phase}", "",
         "## Today's numbers", "",
         f"- Verified postings eligible on hunter's board: {len(roles)}; closing within 14 days: {len(soon)}",
         f"- Applications waiting on Kenneth's click (APPLY-QUEUE.md): {queue_n}",
         f"- Applications the autopilot submitted, all time: {len(submitted)}",
         f"- Outreach queued to the transport / confirmed sent by it, all time: {len(queued)} / {len(auto_sent)}",
         f"- Postings still needing a packet (hunter requests): {packets_needed}; firms needing a door (extro requests): {doors_needed}",
         f"- STAR cards added to the st-interview deck, all time: {len(cards)}", "",
         "## Deadlines inside 14 days", ""]
    L += [f"- {r['_closes']} ({(r['_closes'] - today).days}d): {r.get('employer', '')}, {r.get('role', '')} "
          f"[{r['_slug']}]" for r in soon] or ["- none"]
    if authority is not None:
        L += ["", "## LinkedIn authority (Kenneth posts by hand)", ""] + authority
    if offers is not None:
        L += ["", "## Offers (counter drafts; Kenneth sends)", ""] + offers
    L += ["", "## Honest day-30 outcome", "",
          f"Measured reply rate on logged sends (areas/network/learning/outcomes.jsonl): {len(replied)}/{len(sent)}"
          f" = {rate:.0%}, {len(calls)} call(s) booked. With {weekdays_left} weekdays left at the transport's cap of 10, "
          f"the ceiling is {len(auto_sent) + cap_left} sends and about {proj} replies at that rate, if the transport is "
          "armed and verified doors exist to fill it (today the binding limit is verified doors, not the cap).",
          "An offer inside 30 days is not a realistic expectation for a class-of-2029 sophomore in S&T: the bank SA "
          "cycle for his year opens in 2027. The measurable day-30 result is live recruiting conversations (OUTCRY's "
          "north star) and every open seat applied to.", "",
          "## Log", ""]
    L += log_lines
    return NL.join(L) + NL


# ------------------------------------------------------------------ ledger-backed state (caps per DAY, not per run)

def now_iso() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


def ev_rows(led: list[dict], ev: str | tuple, day: dt.date | None = None) -> list[dict]:
    evs = (ev,) if isinstance(ev, str) else ev
    return [x for x in led if x.get("ev") in evs and (day is None or x.get("day") == day.isoformat())]


def _date(s) -> dt.date | None:
    m = re.match(r"(\d{4}-\d{2}-\d{2})", str(s or "").strip())
    try:
        return dt.date.fromisoformat(m.group(1)) if m else None
    except ValueError:
        return None


def live_queued(led: list[dict], today: dt.date, ttl_days: int) -> list[dict]:
    """OUTREACH_QUEUED rows that still count: sent (OUTREACH_SENT), or queued within the pack TTL. A queued item the
    transport never sent stops counting once it ages out, so a denied draft doesn't burn the door, the role and the
    firm forever (checker 11-18 new #4)."""
    sent = {x.get("contact") for x in ev_rows(led, "OUTREACH_SENT")}
    since = today - dt.timedelta(days=ttl_days)
    return [x for x in ev_rows(led, "OUTREACH_QUEUED")
            if x.get("contact") in sent or (_date(x.get("day")) or today) >= since]


def firms_touched(led: list[dict], contacts: list[dict], today: dt.date, days: int, ttl_days: int = 10,
                  sent_dates: dict | None = None) -> list[tuple[str, str]]:
    """(firm, why) for every firm someone was first-emailed at in the last `days` days: by this autopilot (ledger),
    by hand (a contact's first_touch / last_touch), or from SHU Outlook (the Sent dump). One door per firm across
    runs (verifier #9; checker 11-18: SHU-only sends didn't cool their firms)."""
    since = today - dt.timedelta(days=days)
    out = []
    for x in live_queued(led, today, ttl_days):
        d = _date(x.get("day"))
        if d and d >= since and x.get("employer"):
            out.append((x["employer"], f"autopilot emailed {x.get('contact')} there on {d}"))
    sent_dates = sent_dates or {}
    for c in contacts:
        em = (c.get("email") or "").strip().lower()
        dates = [v for v in (_date(c.get("first_touch")), _date(c.get("last_touch")), sent_dates.get(em)) if v]
        d = max(dates, default=None)
        firm = c.get("firm") or (c.get("role", "").split(" @ ")[-1] if " @ " in c.get("role", "") else "")
        if d and d >= since and firm:
            out.append((firm, f"{c['_slug']} emailed {d}" + (" (SHU Sent)" if d == sent_dates.get(em) else "")))
    return out


SHU_SENT = STATE_DIR / "shu-sent.json"
LEGACY_SENT = REPO / "areas" / "network" / "learning" / "outlook-sent.json"


def shu_sent(today: dt.date, ocfg: dict) -> tuple[dict[str, dt.date | None], str]:
    """{address: last date Kenneth emailed it from SHU} from shu_sent_dump.ps1 (run-autopilot.ps1 runs it first).
    Returns (addresses, problem). The CRM alone missed five people emailed from SHU on 11-10 (verifier #10), so
    outreach fails CLOSED unless today's dump came from the SHU mailbox and read a plausible number of messages."""
    addrs: dict[str, dt.date | None] = {}
    for p in (SHU_SENT, LEGACY_SENT):
        try:
            d = json.loads(read(p) or "{}")
        except Exception:  # noqa: BLE001
            continue
        for x in d.get("addresses", []) + [r for m in d.get("messages", []) for r in (m.get("to") or [])]:
            if isinstance(x, str) and "@" in x:
                addrs.setdefault(x.strip().lower(), None)
        for k, v in (d.get("last_sent") or {}).items():
            addrs[k.strip().lower()] = _date(v)
    try:
        dump = json.loads(read(SHU_SENT) or "{}")
    except Exception:  # noqa: BLE001
        dump = {}
    exported = _date(dump.get("exported"))
    if not exported:
        return addrs, f"SHU Sent Items have not been read ({rel(SHU_SENT)} missing): run shu_sent_dump.ps1"
    if (today - exported).days > ocfg["shu_sent_max_age_days"]:
        return addrs, f"SHU Sent Items last read {exported}, not today: the dump failed or didn't run"
    if int(dump.get("messages_read") or 0) < ocfg["shu_sent_min_messages"]:
        return addrs, f"SHU Sent dump read only {dump.get('messages_read')} messages (wrong store or empty read)"
    if ocfg["shu_sent_mailbox"].lower() not in str(dump.get("store", "")).lower():
        return addrs, f"SHU Sent dump read store {dump.get('store')!r}, not the SHU mailbox"
    return addrs, ""


# ------------------------------------------------------------------ the run

def dispatch(agent: str, brief: Path, cfg: dict) -> str:
    cmd = [sys.executable, str(REPO / cfg["dispatch"]["spawn"]), agent, rel(brief), "--from", "career-autopilot",
           "--timeout", str(cfg["dispatch"]["timeout_s"])]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                           timeout=cfg["dispatch"]["timeout_s"] + 120, cwd=str(REPO))
        return f"spawn.py {agent} exit {p.returncode}: {(p.stdout or p.stderr).strip()[-300:]}"
    except Exception as exc:  # noqa: BLE001
        return f"spawn.py {agent} did not run: {exc!r}"


def cmd_run(a) -> int:
    cfg = load_cfg()
    if a.max_postings:
        cfg["caps"]["max_postings_per_day"] = a.max_postings
    today = dt.date.fromisoformat(a.date) if a.date else today_et()
    live = not a.dry_run
    outdir = HERE / "runs" / (today.isoformat() + ("" if live else "-dryrun") + (f"-{a.label}" if a.label else ""))
    outdir.mkdir(parents=True, exist_ok=True)
    say: list[str] = []

    def p(line: str = "") -> None:
        say.append(line)
        print(line)

    p(f"career-autopilot {'LIVE' if live else 'DRY RUN'} {today} (ET)  out: {rel(outdir)}")
    led = ledger_rows()
    if live and ev_rows(led, "RUN_DONE", today) and not a.force:
        p(f"A live run already finished today ({today}); nothing to do. --force runs again (caps still hold per day).")
        return 0
    caps = cfg["caps"]

    def left(cap_key: str, ev) -> int:
        return max(0, caps[cap_key] - len(ev_rows(led, ev, today)))

    def log(rows: list[dict]) -> None:  # side effects are ledgered the moment they happen (crash-safe re-runs)
        if live and rows:
            ledger_append(rows)
            led.extend(rows)

    if live:
        log([{"ts": now_iso(), "day": today.isoformat(), "ev": "RUN_START"}])
    content = load_content()
    record_src = record_source(content)
    done_slugs = {x.get("role_slug") for x in ev_rows(led, "PACKET_PROCESSED")}
    processed_on = {x.get("role_slug"): _date(x.get("day")) for x in ev_rows(led, "PACKET_PROCESSED")}
    still = live_queued(led, today, cfg["outreach"]["pack_ttl_days"]) + ev_rows(led, "OUTREACH_SENT")
    touched = {x.get("contact") for x in still} | {(x.get("to") or "").lower() for x in still}
    outs = outcome_rows()
    touched |= {o.get("id") for o in outs}
    sent_addrs, sent_problem = shu_sent(today, cfg["outreach"])
    touched |= set(sent_addrs)
    p(f"[guard] SHU Sent Items: {len(sent_addrs)} addresses on file"
      f"{'; OUTREACH HELD: ' + sent_problem if sent_problem else ''}")

    # 2. pull
    roles, counts = pull(cfg, today, a.only)
    p(f"\n[pull] {counts['roles']} role files -> {counts['eligible']} verified + in scope + unapplied "
      f"(excluded: {', '.join(f'{k} {v}' for k, v in counts.items() if k not in ('roles', 'eligible'))})")
    post_left = left("max_postings_per_day", "PACKET_PROCESSED")
    fresh = [r for r in roles if r["_slug"] not in done_slugs][:post_left]
    p(f"[pull] processing {len(fresh)} today ({post_left} of {caps['max_postings_per_day']} left for {today}, "
      f"closing soonest first; {len([r for r in roles if r['_slug'] in done_slugs])} already processed on earlier days)")

    # 3. packets
    packets, hunter_req = [], []
    for r in fresh:
        pk = build_packet(r, record_src)
        packets.append(pk)
        if pk["packet"] != "drafted":
            hunter_req.append(pk)
    log([{"ts": now_iso(), "day": today.isoformat(), "ev": "PACKET_PROCESSED", "role_slug": pk["slug"],
          "problems": pk["problems"]} for pk in packets if pk["packet"] == "drafted"])
    prior_probs: dict[str, list[str]] = {}
    for x in ev_rows(led, "PACKET_PROCESSED"):  # latest row wins
        prior_probs[x.get("role_slug")] = list(x.get("problems") or [])
    p(f"\n[packet] {len(packets)} assembled: "
      f"{sum(1 for x in packets if not x['problems'])} clean, {len(hunter_req)} need hunter, "
      f"{sum(1 for x in packets if x['problems'] and x['packet'] == 'drafted')} drafted with a problem")
    for pk in packets:
        ats = pk.get("ats", {})
        cov = f"{ats.get('coverage_pct')}%" if ats.get("coverage_pct") is not None else "n/a (no posting text on disk)"
        p(f"  - {pk['slug']}: resume {Path(pk['resume_pdf']).name if pk['resume_pdf'] else 'MISSING'} | ATS "
          f"{'pass' if ats.get('ok') else 'FAIL'} | coverage {cov} | letter "
          f"{'yes' if pk['cover_letter'] else 'no'}{' | ' + '; '.join(pk['problems']) if pk['problems'] else ''}")
        if ats.get("supported_missing"):
            p(f"      posting terms on Kenneth's record but not on this page: {', '.join(ats['supported_missing'])}"
              f" (tailor with bin/resume/fit_one.py; never add one he hasn't done)")

    # 4 + 5. door + outreach
    contacts = load_contacts()
    pack_live = REPO / cfg["outreach"]["pack"]
    pack_dry = REPO / cfg["outreach"]["dryrun_pack"]
    claimed_ids, claimed_emails = outbox_claims({pack_live.parent, pack_dry.parent})
    aliases = cfg["firm_aliases"]
    ocfg = cfg["outreach"]
    drafts = load_drafts(REPO / ocfg["extro_drafts"])
    recent = firms_touched(led, contacts, today, ocfg["firm_cooldown_days"], ocfg["pack_ttl_days"], sent_addrs)
    # Postings processed on an earlier day still wait for a door until one is found (verifier #5): extro's door
    # lands in the CRM after the run that asked for it, so the next runs must look again.
    queued_roles = {x.get("role_slug") for x in live_queued(led, today, ocfg["pack_ttl_days"])}
    retry_from = today - dt.timedelta(days=ocfg["door_retry_days"])
    pending = [_light_packet(r, prior_probs.get(r["_slug"])) for r in roles if r["_slug"] in done_slugs and r["_slug"] not in queued_roles
               and r["_slug"] not in {pk["slug"] for pk in packets}
               and (processed_on.get(r["_slug"]) or today) >= retry_from]
    pool = [pk for pk in packets + pending if pk["packet"] == "drafted"]
    auto, manual, extro_req, draft_req, cooled, used_firms = [], [], [], [], [], []
    for pk in pool:
        if any(same_firm(pk["employer"], f, aliases) for f in used_firms):
            continue  # one door per firm, even when the firm has two postings today ("Citi" = "Citigroup Global Markets")
        used_firms.append(pk["employer"])
        hit = next((why for f, why in recent if same_firm(pk["employer"], f, aliases)), None)
        if hit:  # one door per firm ACROSS runs (verifier #9)
            cooled.append((pk, hit))
            continue
        door, seen = pick_door(pk, contacts, aliases, claimed_ids, claimed_emails, touched)
        if not door:
            extro_req.append((pk, seen))
            continue
        d = drafts.get(door["_slug"])
        if not d or str(d.get("role_slug") or pk["slug"]) != pk["slug"]:
            draft_req.append((pk, door))  # extro writes it from the contact file; picked up next run
            continue
        m = outreach_from_draft(d, door, pk)
        probs = local_outreach_checks(m, door, record_src)
        if sent_problem:
            probs.append(sent_problem)
        if class_standing(today) not in ("freshman", "sophomore"):
            # policy.SAFE's identity template knows only freshman/sophomore: the true line would be denied and the
            # door burned. Hold until ANVIL widens it (checker #10 / ultron RG4-P2-3).
            probs.append(f"transport's identity allowlist doesn't accept '{class_standing(today)}' yet")
        if probs:
            m["held"] = probs
            manual.append(m)
        elif m["lane"] in ocfg["auto_lanes"]:
            auto.append(m)
        else:
            m["held"] = [f"lane {m['lane']!r}: the 10-26 auto-send decision covers S&T only"]
            manual.append(m)
    out_left = left("max_outreach_per_day", "OUTREACH_QUEUED")
    auto = auto[:out_left]
    p(f"\n[door+outreach] {len(pool)} postings looking for a door ({len(pending)} carried from earlier days): "
      f"{len(auto)} for the transport ({out_left} left today), {len(manual)} held, {len(draft_req)} door(s) waiting "
      f"for extro's draft, {len(extro_req)} firm(s) with no verified untouched door, {len(cooled)} firm(s) in the "
      f"{ocfg['firm_cooldown_days']}-day cooldown")
    for m in auto + manual:
        p(f"  - {m['id']} <{m['to']}> re {m['role_slug']}{'  HELD: ' + '; '.join(m['held']) if m.get('held') else ''}")
    for pk, c in draft_req:
        p(f"  - door {c['_slug']} at {short_employer(pk['employer'])} for {pk['slug']}: extro writes the first touch")
    for pk, why in cooled:
        p(f"  - {short_employer(pk['employer'])} ({pk['slug']}) skipped: {why}")
    for pk, seen in extro_req:
        p(f"  - no email door at {short_employer(pk['employer'])} for {pk['slug']}"
          f"{' (CRM: ' + '; '.join(seen[:4]) + ')' if seen else ' (0 contacts at this firm in the CRM)'}"
          f"{'; LinkedIn-only door(s), sent by hand: ' + ', '.join(pk['linkedin_doors'][:3]) if pk.get('linkedin_doors') else ''}")

    pack = pack_live if live else pack_dry
    keep, dropped = [], []
    if live and pack.exists():
        # Carried items are RE-CHECKED every run, and the pack is rewritten even on quiet days, so the TTL holds
        # (checker 11-18 new #3) and nobody emailed since from SHU or by hand gets a second first touch (ultron
        # RG4-P2-2). A stale SHU dump drops every carried item.
        try:
            old = json.loads(read(pack) or "[]")
        except Exception:  # noqa: BLE001
            old = []
        ttl = (today - dt.timedelta(days=ocfg["pack_ttl_days"])).isoformat()
        eligible = {r["_slug"] for r in roles}
        cmap = {c["_slug"]: c for c in contacts}
        sent_ids = {x.get("contact") for x in ev_rows(led, "OUTREACH_SENT")}
        new_ids = {m["id"] for m in auto}
        out_ids = {o.get("id") for o in outs}
        for it in old if isinstance(old, list) else []:
            cid, c = it.get("id"), cmap.get(it.get("id"))
            if cid in new_ids:
                continue
            why = ("sent" if cid in sent_ids else
                   "past the pack TTL" if str(it.get("queued", "")) < ttl else
                   sent_problem if sent_problem else
                   "posting no longer eligible" if it.get("role_slug") not in eligible else
                   "contact file missing" if not c else
                   "emailed outside the autopilot" if (it.get("to", "").lower() in sent_addrs or cid in out_ids) else
                   "contact file now has first_touch/blocked_by/bounce" if any(
                       str(c.get(k, "")).strip() for k in ("first_touch", "blocked_by", "email_bounced", "email_dead")) else
                   "contact no longer cold" if not str(c.get("status", "")).lower().startswith("cold") else None)
            (dropped.append((cid, why)) if why else keep.append(it))
    for m in auto:
        m["queued"] = today.isoformat()
    if dropped:
        p(f"[pack] dropped {len(dropped)} carried item(s): " + "; ".join(f"{i} ({w})" for i, w in dropped[:8]))
    verdict = ""
    if auto or keep or (live and pack.exists()):
        pack.parent.mkdir(parents=True, exist_ok=True)
        pack.write_text(json.dumps(keep + auto, indent=1, ensure_ascii=False) + NL, encoding="utf-8")
        log([{"ts": now_iso(), "day": today.isoformat(), "ev": "OUTREACH_QUEUED", "contact": m["id"],
              "to": m["to"].lower(), "role_slug": m["role_slug"], "employer": m["employer"]} for m in auto])
        if keep or auto:
            verdict = transport_check(pack)
            p(f"\n[transport] st-autosend `run.py check` on {rel(pack)}:")
            for ln in verdict.splitlines():
                p("  " + ln)

    # 6. apply
    # .eml drafts embed both PDFs (~0.5 MB each): kept outside the auto-pushed repo, like the ledger.
    queue_rows, submitted = [], []
    eml_dir = STATE_DIR / "eml" if live else STATE_DIR / "dryrun" / today.isoformat() / "eml"
    ua = cfg["apply"]["user_agent"]
    ready_all = [r for r in roles]  # the queue is rebuilt from everything ready, not only today's batch
    by_slug = {pk["slug"]: pk for pk in packets}
    # A form is attempted at most ONCE, ever (verifier #3): an attempt is ledgered before the POST, so a crash or a
    # second run the same day can never post it again. Unconfirmed = Kenneth checks it by hand.
    attempted = {x.get("role_slug") for x in ev_rows(led, ("APPLY_ATTEMPT", "APPLY_SUBMITTED", "APPLY_FAILED"))}
    confirmed = {x.get("role_slug") for x in ev_rows(led, "APPLY_SUBMITTED")}
    form_left = left("max_form_submits_per_day", "APPLY_ATTEMPT")
    for r in ready_all:
        if r["_slug"] in confirmed:
            continue  # submitted and confirmed: never listed again, so it can't invite a manual duplicate
        pk = by_slug.get(r["_slug"]) or _light_packet(r, prior_probs.get(r["_slug"]))
        if pk["packet"] != "drafted":
            continue
        plat, route = platform(pk["apply_url"])
        item = {"pk": pk, "platform": plat, "route": route, "auto": None}
        blocking = [x for x in pk["problems"] if not x.startswith("no packet")]
        src = record_src + NL + role_text_without_packet(r["_text"])
        if plat == "email":
            item["email"] = email_application(pk, r, eml_dir)
            blocking += [f"email body: {x}" for x in honesty_problems(item["email"]["body"], src)]
            # No audited sender carries attachments, so nothing is ever marked sent here (verifier #11c).
            item["why_manual"] = "email application ready as .eml; " + cfg["apply"]["email_transport_note"]
        elif plat == "google-form" and r["_slug"] in attempted:
            item["why_manual"] = "Google Form already attempted once (ledger): check its confirmation by hand; never re-posted"
        elif plat == "google-form":
            plan = plan_form(pk, probe_google_form(pk["apply_url"], ua))
            item["form"] = plan
            ans_probs = [f"form answer: {x}" for v in (plan.get("payload") or {}).values()
                         for x in honesty_problems(str(v), src)]
            if plan.get("submittable") and not blocking and not ans_probs and cfg["apply"]["google_forms_live"] \
                    and form_left > 0:
                if live:
                    log([{"ts": now_iso(), "day": today.isoformat(), "ev": "APPLY_ATTEMPT", "role_slug": pk["slug"]}])
                    form_left -= 1
                    try:
                        res = submit_form(plan, ua)
                    except Exception as exc:  # noqa: BLE001  an HTTP error must not crash the run mid-batch
                        res = f"error {type(exc).__name__}: {str(exc)[:120]}"
                    ok = res == "submitted"
                    log([{"ts": now_iso(), "day": today.isoformat(), "ev": "APPLY_SUBMITTED" if ok else "APPLY_FAILED",
                          "role_slug": pk["slug"], "result": res}])
                    if ok:
                        item["auto"] = "submitted"
                        submitted.append(item)
                    else:
                        item["why_manual"] = f"Google Form POST did not confirm ({res}): check by hand, not retried"
                else:
                    item["auto"] = "would submit"
                    form_left -= 1
            else:
                why = plan.get("why") or ("daily form cap reached" if form_left <= 0 else "")
                item["why_manual"] = f"Google Form: {why}" + (f" ({'; '.join(ans_probs[:3])})" if ans_probs else "")
                if plan.get("unmapped"):
                    item["why_manual"] += f" ({'; '.join(plan['unmapped'][:6])})"
        else:
            item["why_manual"] = route
        if blocking and not item.get("why_manual"):
            item["why_manual"] = "; ".join(blocking)
        queue_rows.append(item)
    autos = [x for x in queue_rows if x["auto"]]
    p(f"\n[apply] {len(queue_rows)} ready applications: {len(autos)} auto-{'submitted' if live else 'submittable'}, "
      f"{len(queue_rows) - len(autos)} to Kenneth's one-click queue")
    from collections import Counter
    for k, n in Counter((x["platform"].split(":")[0], x["why_manual"] or x["auto"]) for x in queue_rows).most_common():
        p(f"  {n:3d}  {k[0]}: {str(k[1])[:150]}")
    queue_md = render_queue(queue_rows, today, cfg, {pk["slug"] for pk in packets})
    qpath = (REPO / cfg["apply"]["queue"]) if live else outdir / "APPLY-QUEUE.md"
    qpath.parent.mkdir(parents=True, exist_ok=True)
    qpath.write_text(queue_md, encoding="utf-8")

    # 7. STAR
    bank = json.loads(read(BANK) or "{}").get("questions", [])
    wb = (json.loads(read(WORKBOOK) or "{}") or {}).get("question_bank", [])
    cards, seen_ids = [], set()
    for pk in packets:
        if pk["packet"] != "drafted":
            continue
        for c in star_cards(pk, read(REPO / pk["posting_txt"]) if pk["posting_txt"] else "", content, cfg, bank, wb, today):
            probs = honesty_problems(c["a"], record_src + NL + read(WORKBOOK) + NL + read(BANK))
            if c["id"] not in seen_ids and not probs:
                cards.append(c)
                seen_ids.add(c["id"])
    have = set()
    for ln in read(DECK_DIR / "deck.jsonl").splitlines():
        try:
            have.add(json.loads(ln).get("id"))
        except Exception:  # noqa: BLE001  a malformed line is deckStore's to keep, not ours to read
            continue
    new_cards = [c for c in cards if c["id"] not in have]
    added = deck_add(new_cards) if live and new_cards else 0
    p(f"\n[star] {len(new_cards)} new STAR card(s) for track {TRACK} ({len(cards) - len(new_cards)} already on the deck)"
      f"{'; added ' + str(added) if live else '; staged in deck-additions.jsonl'}")
    (outdir / "deck-additions.jsonl").write_text("".join(json.dumps(c, ensure_ascii=False) + NL for c in new_cards),
                                                 encoding="utf-8")

    # dispatch briefs (hunter packets, extro doors)
    hb = outdir / "hunter-packet-request.md"
    eb = outdir / "extro-door-request.md"
    # Per-DAY caps and a re-ask cooldown, both from the ledger (verifier #5 and #8): a firm not asked for today
    # stays pending and is asked on a later day, never dropped.
    asked_recent = {(x.get("kind"), x.get("key")) for x in ev_rows(led, "EXTRO_REQUESTED")
                    if (_date(x.get("day")) or today) >= today - dt.timedelta(days=ocfg["rerequest_days"])}
    hunter_asked = {x.get("role_slug") for x in ev_rows(led, "HUNTER_REQUESTED")
                    if (_date(x.get("day")) or today) >= today - dt.timedelta(days=ocfg["rerequest_days"])}
    hreq = [pk for pk in hunter_req if pk["slug"] not in hunter_asked][: left("max_hunter_packets_per_day", "HUNTER_REQUESTED")]
    ereq = [(pk, s) for pk, s in extro_req if ("door", " ".join(firm_tokens(pk["employer"]))) not in asked_recent]
    ereq = ereq[: max(0, caps["max_extro_doors_per_day"] - len([x for x in ev_rows(led, "EXTRO_REQUESTED", today)
                                                                 if x.get("kind") == "door"]))]
    dreq = [(pk, c) for pk, c in draft_req if ("draft", c["_slug"]) not in asked_recent]
    dreq = dreq[: max(0, caps["max_extro_drafts_per_day"] - len([x for x in ev_rows(led, "EXTRO_REQUESTED", today)
                                                                  if x.get("kind") == "draft"]))]
    if hreq:
        hb.write_text(hunter_brief(hreq, today), encoding="utf-8")
    if ereq or dreq:
        eb.write_text(extro_brief(ereq, today, dreq, REPO / ocfg["extro_drafts"]), encoding="utf-8")
    disp = []
    if live:
        if hreq:
            log([{"ts": now_iso(), "day": today.isoformat(), "ev": "HUNTER_REQUESTED", "role_slug": pk["slug"]} for pk in hreq])
            disp.append(dispatch("hunter", hb, cfg))
        if ereq or dreq:
            log([{"ts": now_iso(), "day": today.isoformat(), "ev": "EXTRO_REQUESTED", "kind": "door",
                  "key": " ".join(firm_tokens(pk["employer"])), "role_slug": pk["slug"]} for pk, _ in ereq]
                + [{"ts": now_iso(), "day": today.isoformat(), "ev": "EXTRO_REQUESTED", "kind": "draft",
                    "key": c["_slug"], "role_slug": pk["slug"]} for pk, c in dreq])
            disp.append(dispatch("extro", eb, cfg))
    p(f"\n[dispatch] hunter packet mode: {len(hreq)} role(s); extro: {len(ereq)} door(s) to find, {len(dreq)} first "
      f"touch(es) to write{'' if live else ' (dry run: briefs written, nothing spawned)'}")
    for d in disp:
        p("  " + d)

    # 1. plan (last, so it reads what this run did)
    st = json.loads(read(STATE) or "{}")
    start = dt.date.fromisoformat(st.get("plan_start", today.isoformat()))
    log_line = (f"- {today}: {len(fresh)} postings processed, {len(auto)} outreach to the transport, "
                f"{len(manual)} manual, {len(autos)} applications auto, {len(queue_rows) - len(autos)} queued for "
                f"Kenneth, {len(new_cards)} STAR cards, {len(hreq)} hunter + {len(ereq) + len(dreq)} extro requests"
                f"{'' if live else ' (dry run)'}")
    plan_path = HERE / "PLAN-30.md"
    old_log = [ln for ln in read(plan_path).split("## Log", 1)[-1].splitlines() if ln.startswith("- ")] \
        if plan_path.exists() else []
    old_log = [ln for ln in old_log if not ln.startswith(f"- {today}:")]
    offers = offer_lines(qq.load(), record_src, today, OFFERS_DIR if live else outdir / "offers", live, content)
    authority = authority_lines()
    p(f"\n[offers] {sum(1 for x in offers if '; card ' in x)} offer card(s); [authority] "
      f"{sum(1 for x in authority if x.startswith('- READY'))} post draft(s) READY, headline variants "
      f"{'on file' if HEADLINES.exists() else 'none'}")
    plan = plan_md(today, start, roles, led, len(queue_rows) - len(autos), outs, old_log + [log_line],
                   len(extro_req), len(hunter_req), authority, offers)
    (plan_path if live else outdir / "PLAN-30.preview.md").write_text(plan, encoding="utf-8")
    p(f"\n[plan] day {(today - start).days + 1} of 30 -> {rel(plan_path if live else outdir / 'PLAN-30.preview.md')}")

    # what goes out, exactly
    outbound = {"date": today.isoformat(), "mode": "live" if live else "dry-run",
                "emails_to_transport": [{k: m[k] for k in ("id", "to", "subject", "body")} for m in auto],
                "emails_manual": [{k: m.get(k) for k in ("id", "to", "subject", "body", "held")} for m in manual],
                "applications_auto": [_app_out(x) for x in autos],
                "applications_queued": [_app_out(x) for x in queue_rows if not x["auto"]],
                "transport_check": verdict}
    (outdir / "outbound.json").write_text(json.dumps(outbound, indent=1, ensure_ascii=False) + NL, encoding="utf-8")
    p("\n================ WHAT WOULD GO OUT" if not live else "\n================ WHAT WENT OUT")
    if not auto and not autos:
        p("Nothing. No email and no application clears every rule today (reasons above).")
    for m in auto:
        p(f"\n--- EMAIL via st-autosend (Gmail kenneth.lionel73@, paced 10/day) to {m['to']}")
        p(f"Subject: {m['subject']}")
        p(m["body"] + "\n[mailbox signature]")
    for x in autos:
        p(f"\n--- APPLICATION {x['pk']['slug']} ({x['platform']}): {x['auto']}")
        if x.get("form"):
            p(f"POST {x['form']['action']}  fields: {sorted(x['form']['payload'])}")
    if live:
        # PACKET_PROCESSED, OUTREACH_QUEUED, APPLY_* and *_REQUESTED rows were written as they happened.
        rows = [{"ts": now_iso(), "day": today.isoformat(), "ev": "STAR_ADDED", "id": c["id"], "role_slug": c["role"]}
                for c in new_cards[:added]]
        rows += reconcile_sends(led, today)
        rows.append({"ts": now_iso(), "day": today.isoformat(), "ev": "RUN_DONE"})
        log(rows)
        if "plan_start" not in st:
            STATE_DIR.mkdir(parents=True, exist_ok=True)
            STATE.write_text(json.dumps({"plan_start": today.isoformat()}), encoding="utf-8")
    (outdir / "REPORT.md").write_text("# career-autopilot " + ("live" if live else "dry run") + f" {today}\n\n```\n"
                                      + NL.join(say) + "\n```\n", encoding="utf-8")
    return 0


def reconcile_sends(led: list[dict], today: dt.date) -> list[dict]:
    """A queued email counts as sent once the transport's write-through stamped the contact file."""
    sent = {x.get("contact") for x in led if x.get("ev") == "OUTREACH_SENT"}
    out = []
    for x in led:
        if x.get("ev") != "OUTREACH_QUEUED" or x.get("contact") in sent:
            continue
        fm = parse_fm(read(CONTACTS / f"{x['contact']}.md"))
        if fm.get("first_touch"):
            out.append({"ts": dt.datetime.now().isoformat(timespec="seconds"), "day": today.isoformat(),
                        "ev": "OUTREACH_SENT", "contact": x["contact"], "to": x.get("to"),
                        "first_touch": fm["first_touch"], "by": fm.get("first_touch_by", "")})
            sent.add(x["contact"])
    return out


def _light_packet(r: dict, prior: list[str] | None = None) -> dict:
    """A packet rebuilt on a later day without the ATS run. `prior` = the problems the full build found on the day
    it was processed (from its PACKET_PROCESSED row), so the queue's "Check first" line survives (checker #6)."""
    blocks, meta = ab.parse_packet(r["_text"])
    pk = {"slug": r["_slug"], "employer": r.get("employer", ""), "role": r.get("role", ""), "lane": r.get("lane", ""),
          "closes": r.get("closes", ""), "score": r["_score"], "eligible": r.get("eligible", ""),
          "apply_url": r.get("apply_url", ""), "packet": str(r.get("packet", "")).strip(),
          "reviewed": reviewed_ok(str(r.get("reviewed", ""))), "cv_variant": r.get("cv_variant", ""),
          "resume_pdf": str(resume_pdf(r, meta) or ""), "posting_txt": "", "time_to_submit": meta.get("time_to_submit", ""),
          "blocks": blocks, "cover_letter": letter_only(block_text(find_block(blocks, "cover letter", "statement"))),
          "short_answers": find_block(blocks, "short-answer bank"), "missing": [], "problems": [], "ats": {}}
    pk["cover_letter_pdf"] = cover_letter_pdf(r)
    if not pk["reviewed"]:
        pk["problems"].append("packet never had the fresh-context reviewer pass (hunter.md: not queue-eligible)")
    for x in prior or []:
        if x not in pk["problems"]:
            pk["problems"].append(x)
    return pk


def _app_out(x: dict) -> dict:
    pk = x["pk"]
    o = {"slug": pk["slug"], "employer": pk["employer"], "role": pk["role"], "closes": pk["closes"],
         "platform": x["platform"], "apply_url": pk["apply_url"], "resume_pdf": pk["resume_pdf"],
         "why_manual": x.get("why_manual"), "auto": x.get("auto")}
    if x.get("email"):
        o["email"] = {k: x["email"][k] for k in ("to", "subject", "body", "attachments", "eml")}
    if x.get("form"):
        o["form"] = x["form"]
    return o


def render_queue(rows: list[dict], today: dt.date, cfg: dict, todays: set[str]) -> str:
    far = "9999-12-31"
    rows = sorted(rows, key=lambda x: (str(x["pk"]["closes"]) if re.match(r"\d{4}-", str(x["pk"]["closes"])) else far,
                                       -x["pk"]["score"]))
    inline_until = today + dt.timedelta(days=cfg["caps"]["full_packet_inline_days"])
    L = [f"# Apply queue ({today}): one click each", "",
         "Built by os/career/autopilot/autopilot.py from hunter's role files. Every item passed the board's scope "
         "rules and has a finished packet. Why each one is here and not auto-submitted is on its first line. "
         "The same packets have copy buttons on areas/career/apply-board/APPLY.html.", "",
         f"{len(rows)} items. Email applications: double-click the .eml (it opens as a ready compose window with "
         "both PDFs attached) and press Send.", ""]
    for i, x in enumerate(rows, 1):
        pk = x["pk"]
        c = str(pk["closes"])
        days = (dt.date.fromisoformat(c) - today).days if re.match(r"\d{4}-\d\d-\d\d$", c) else None
        L += [f"## {i}. {pk['employer']}: {pk['role']}", "",
              f"- Closes: {c or 'not stated'}{f' ({days} days)' if days is not None else ''} | score {pk['score']} | "
              f"eligible: {str(pk['eligible']).split('#')[0].strip() or '?'} | {pk['time_to_submit'] or 'time not stated'}",
              f"- Not auto-submitted because: {x.get('why_manual') or x.get('auto')}",
              f"- Apply: {pk['apply_url']}",
              f"- Resume: `{pk['resume_pdf'] or 'MISSING: regenerate the cv_variant PDF'}`"
              + (f" | Cover letter PDF: `{pk['cover_letter_pdf']}`" if pk.get("cover_letter_pdf") else ""),
              f"- Packet: areas/career/roles/{pk['slug']}.md"]
        if x.get("email"):
            e = x["email"]
            L += [f"- Email draft: `{e['eml']}` (To {e['to']}, Subject \"{e['subject']}\")"]
        if pk["problems"]:
            L += [f"- Check first: {'; '.join(pk['problems'])}"]
        full = (days is not None and dt.date.fromisoformat(c) <= inline_until) or pk["slug"] in todays
        if full or x.get("email"):
            for b in pk["blocks"]:
                if b["kind"] in ("copy", "answers"):
                    L += ["", f"### {b['title']}", "", block_text(b)]
        L += [""]
    return NL.join(L) + NL


def hunter_brief(reqs: list[dict], today: dt.date) -> str:
    L = [f"# career-autopilot -> hunter, {today}: [packet mode]", "",
         "Build the complete packet for each role below, in the role file, with the fixed sequence from "
         ".claude/agents/hunter.md: draft -> ATS gate -> fresh-context reviewer -> revise once -> set packet: drafted "
         "and reviewed: <date>. Cover letters follow os/career/cover-letters/PLAYBOOK.md. Only Kenneth's real record "
         "(bin/resume/content.py, the attached PDF's text); class of 2029; no referral or relationship that isn't in "
         "the CRM. Do not submit anything. The autopilot picks the packet up on its next run.", ""]
    L += [f"- areas/career/roles/{pk['slug']}.md ({pk['employer']}, {pk['role']}, closes {pk['closes'] or 'not stated'}, "
          f"score {pk['score']})" for pk in reqs]
    return NL.join(L) + NL


def extro_brief(reqs: list, today: dt.date, drafts: list | None = None, drafts_path: Path | None = None) -> str:
    L = [f"# career-autopilot -> extro, {today}", ""]
    if reqs:
        L += ["## A. [CRM mode] one verified door per firm", "",
              "For each firm below, find the campus/early-careers recruiter or the hiring manager for the named posting "
              "(analyst-to-VP on the desk if no recruiter is printed). Five-field sourced gate (name, firm, seat verbatim, "
              "why-them, retrieved first-party URL), email only if printed first-party (email_status: verified AND "
              "email_verified: <YYYY-MM-DD>, never a pattern guess), network s-and-t only for markets roles, crm: st, "
              "status cold, one door per firm (blocked_by for any second name). Write the contact file with real fact "
              "sections (## Gate, ## Why them, ## Career): the first touch is written from them. Public pages only, never "
              "logged-in LinkedIn.", ""]
        for pk, seen in reqs:
            L.append(f"- {pk['employer']}: {pk['role']} (areas/career/roles/{pk['slug']}.md, apply {pk['apply_url']})"
                     + (f". CRM already has: {'; '.join(seen[:5])}" if seen else ". CRM has nobody at this firm."))
        L.append("")
    if drafts:
        L += ["## B. Write the first touch for each verified door below", "",
              f"Append one item per person to `{rel(drafts_path) if drafts_path else 'extro-drafts.json'}` (a JSON list; "
              "create it if missing, never rewrite other items): "
              '{"id": "<contact slug>", "role_slug": "<role slug>", "subject": "...", "body": "...", "written": "'
              f'{today}"}}. The autopilot gates it on its next run and the st-autosend transport sends it, so it must '
              "pass the transport's rules as written:",
              "",
              f"- Body, in this order, blank line between: `Hi <first name>,` / `{identity_line(today)}` (exactly; no "
              "other claim about Kenneth anywhere) / ONE paragraph about this person / the ask / `Best,`. No signature, "
              "no link, no 'Kenneth', 100 words max.",
              "- The personal paragraph comes ONLY from that person's contact file fact sections (Gate, Why them, Talking "
              "point, Career, Bio, Background). Quote a 5+ word fact from them verbatim or name two facts specific to "
              "this person (their desk, a past firm, a school, a move). Nothing that is a note, a guess or a CRM "
              "comment; never their title copied from a `role:` field that carries notes; never 'your site lists you' "
              "unless the source URL is the firm's own domain. Each paragraph must differ from every other draft: no "
              "shared opening words, no template sentence.",
              "- The posting may be named in one short clause if it reads naturally; it is context, not the hook.",
              "- The ask: a short call on a Monday, Wednesday or Friday, plus 'I can work around your schedule.'",
              "- Subject: 7 words max, no colon, about them (not 'Opportunity', not 'Quick question').",
              "- No referral, no 'we met', no relationship the file doesn't record. Class of 2029 only. Never send.",
              ""]
        for pk, c in drafts:
            L.append(f"- {c['_slug']} (areas/network/contacts/{c['_slug']}.md) at {short_employer(pk['employer'])}, "
                     f"role_slug {pk['slug']} ({pk['role']})")
        L.append("")
    return NL.join(L) + NL


LOCK = STATE_DIR / "run.lock"


def with_lock(fn, a) -> int:
    """One live run at a time (checker #9: a manual live run overlapping the scheduled one could POST a form twice).
    A lock older than 3 hours is a dead run's and is taken over."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        if LOCK.exists() and time.time() - LOCK.stat().st_mtime > 3 * 3600:
            LOCK.unlink()
        fd = os.open(str(LOCK), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        print(f"another live run holds {LOCK}; exiting without doing anything")
        return 3
    try:
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        return fn(a)
    finally:
        try:
            LOCK.unlink()
        except OSError:
            pass


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--dry-run", action="store_true", help="everything except sends, submits, dispatches and shared-state writes")
    r.add_argument("--date", help="ET day override, YYYY-MM-DD")
    r.add_argument("--only", help="one role slug")
    r.add_argument("--max-postings", type=int, help="override caps.max_postings_per_day for this run")
    r.add_argument("--label", help="suffix for the run folder (dry runs side by side)")
    r.add_argument("--force", action="store_true", help="run live again after today's run finished (per-day caps still hold)")
    a = ap.parse_args(argv)
    return cmd_run(a) if a.dry_run else with_lock(cmd_run, a)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
