"""first_touch: open each cold email with that business's own review diagnosis.

reviewmine reads a local service business's 1-2 star Google reviews and counts four process leaks
(nobody called back, nobody showed up on time, the quote changed, nobody explained). This file carries
that diagnosis into cruise's first-touch email drafts, so each email opens with ONE leak in the
business's own numbers and asks ONE question about it. Review text never goes into an email: the
counts come from the capture, the words are cruise's.

Class C. No model, no network, NO SEND PATH. It writes draft files and nothing else. The send gate
(bin/outbound/send_gate.py), human_voice.py and gate.config.json are read, never changed, and still
decide everything downstream.

  py -3 -I os/auctus/reviewmine/first_touch.py seed                    # every saved reviewmine run
  py -3 -I os/auctus/reviewmine/first_touch.py seed --raw <raw.json>   # one run
  py -3 -I os/auctus/reviewmine/first_touch.py build areas/auctus/cruise/<date>-reviewmine-diagnosis
  py -3 -I os/auctus/reviewmine/first_touch.py build <dir> --dry-run   # validate only, write nothing

seed    joins each diagnosed business to its pipeline lead and keeps only leads cruise may email:
        a dyno- or bosch-verified address (send_gate's own provenance read), open stage, no reply on
        record, not suppressed, never emailed, not a role inbox. For each it writes the opener
        sentence (computed from the capture, used verbatim), the one question, what Auctus builds
        against that leak, and the gate's `fact` object (source_url = the Maps listing, read_on =
        the run date) into <batch>/seeds.json and brief.md. No body: a filled-in skeleton is the
        template the voice gate exists to deny.
cruise  writes `subject` and `body` into seeds.json, one lead at a time, in its own words.
build   validates every written draft. Passing ones go to <batch>/outbox.json in cruise's outbox
        format; the rest go to held.json with every reason. Passing drafts get one `drafted` row in
        lambo's log.csv (idempotent), the row the auctus-drafts gate counts.

A draft is held, never patched, when:
  * the opener is missing, or isn't the first paragraph after the greeting
  * the body has more than one question mark (one question; the day/time ask is touch 2's job)
  * it names a second leak (classify.py run on the draft itself)
  * it carries 6 consecutive words of that business's captured reviews, or quotation marks
  * it carries a footer (the runner adds the postal address and the reply-stop line)
  * human_voice.py denies it, alone or as sameness against the batch and recent sends
  * send_gate.check_message would deny it once the runner's footer is on

Nothing here enqueues a batch: autosend-queue.json is TORQUE's, and bin/outbound/KILLSWITCH has been
down since 2026-10-27 (71% hard bounce). Exit: 0 ok, 1 refused (bad input), 3 build held a draft.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
OUTBOUND = REPO / "bin" / "outbound"
sys.path.insert(0, str(OUTBOUND))
sys.path.insert(0, str(HERE.parent / "leadsources"))
sys.path.insert(0, str(HERE))

import importlib.util  # noqa: E402

import classify as C  # noqa: E402
import common  # noqa: E402
import send_gate as gate  # noqa: E402  (read-only: config, suppression, provenance, check_message)

# leadsources has its own run.py, so reviewmine's is loaded by path, never by name.
_spec = importlib.util.spec_from_file_location("reviewmine_run", HERE / "run.py")
RM = importlib.util.module_from_spec(_spec)  # score(), PLAIN, QUESTION: the same numbers the call-prep card shows
_spec.loader.exec_module(RM)  # type: ignore[union-attr]
from human_voice import MAX_BATCH_SHARE, FOOTER_RE, batch_boilerplate, check_voice, words  # noqa: E402

DEALS = REPO / "areas" / "auctus" / "lambo" / "deals.json"
LOG = REPO / "areas" / "auctus" / "lambo" / "log.csv"
CRUISE = REPO / "areas" / "auctus" / "cruise"
AUDIT = OUTBOUND / "audit.jsonl"
OPEN_STAGES = ("sourced", "contacted")
TX = ("CLICKING", "SENT", "UNCONFIRMED")  # transport records: this address may have received mail
QUOTE_RUN = 6        # this many consecutive words from a captured review = a pasted quote
MIN_LEAK = 2         # one old review is an anecdote, not a diagnosis (one recent one is enough)
FREEMAIL = {"gmail.com", "yahoo.com", "hotmail.com", "outlook.com", "aol.com", "icloud.com", "comcast.net",
            "verizon.net", "optonline.net", "att.net", "live.com", "msn.com", "me.com"}
NUM = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
QUOTES = ("\"", "“", "”")


class Refused(Exception):
    pass


def today() -> str:
    return dt.date.today().isoformat()


def rel(p: Path) -> str:
    try:
        return str(Path(p).resolve().relative_to(REPO)).replace("\\", "/")
    except ValueError:
        return str(p).replace("\\", "/")


def n2w(n: int) -> str:
    return NUM[n] if 0 <= n < len(NUM) else str(n)


def _key(s: object) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(s or "").lower())


def domain(url_or_email: str) -> str:
    s = (url_or_email or "").strip().lower()
    if "@" in s:
        s = s.split("@", 1)[1]
    s = re.sub(r"^[a-z]+://", "", s).split("/")[0].split("?")[0]
    return s[4:] if s.startswith("www.") else s


# ------------------------------------------------------------------ the diagnosis

def opener(d: dict) -> str:
    """The first sentence of the email, from the capture's numbers only. Prospect-facing: second
    person, no quote, no claim the count doesn't support ("I read" = the sample, not their history)."""
    k, n, low, r = d["leak"], d["count"], d["low_n"], d["recent"]
    plain = RM.PLAIN[k]
    if low == 1:
        head = f"The one 1 or 2 star review I read on your Google listing says {plain}"
    elif n == low:
        head = f"All {n2w(low)} of the 1 and 2 star reviews I read on your Google listing say {plain}"
    else:
        verb = "says" if n == 1 else "say"
        head = f"{n2w(n).capitalize()} of the {n2w(low)} 1 and 2 star reviews I read on your Google listing {verb} {plain}"
    if r == 0:
        tail = ""
    elif r == n:
        tail = ", from the last year" if n == 1 else (", both from the last year" if n == 2 else ", all from the last year")
    else:
        tail = f", {n2w(r)} of them from the last year"
    return head + tail + "."


def diagnose(b: dict, raw: dict, path: Path) -> dict | None:
    """One business's diagnosis from a saved reviewmine capture, or None when there's no leak to lead with."""
    b = RM.score(dict(b))
    if not b["core_n"] or not b.get("top"):
        return None
    k = b["top"]
    d = {
        "business": b.get("name", ""), "key": common.norm_key(b.get("name", "")),
        "phone": common.phone10(b.get("phone", "")), "site": domain(b.get("website", "")),
        "maps_url": str(b.get("url", "")).split("?")[0], "read_on": raw.get("run", ""),
        "trade": raw.get("trade", ""), "area": raw.get("area", ""), "raw": str(path),
        "leak": k, "count": b["counts"][k], "recent": b["recent_counts"][k], "low_n": b["low_n"],
        "unanswered": b["unanswered_n"], "other_leaks": {x: v for x, v in b["counts"].items() if v and x != k},
        "_texts": [str(r.get("text") or "") for r in b.get("low_reviews", [])],  # quote check only, never written
    }
    d["thin"] = d["count"] < MIN_LEAK and d["recent"] < 1
    d["opener"] = opener(d)
    d["question"] = RM.QUESTION[k]
    d["fix"] = C.FIX[k][1]
    return d


def raw_paths(given: list[str]) -> list[Path]:
    if given:
        return [Path(p) for p in given]
    return sorted(RM.RAW.glob("*.json")) if RM.RAW.exists() else []


def load_diagnoses(paths: list[Path]) -> tuple[list[dict], list[str]]:
    """Newest capture wins per business. Raw captures are untrusted page data: parsed as JSON,
    scored by regex, and only their counts leave this function."""
    best: dict[str, dict] = {}
    notes: list[str] = []
    for p in paths:
        try:
            raw = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            notes.append(f"{p.name}: unreadable ({type(e).__name__}), skipped")
            continue
        if raw.get("gated") and not raw.get("businesses"):
            notes.append(f"{p.name}: stopped by Google's sign-in wall before any business was read")
            continue
        for b in raw.get("businesses") or []:
            d = diagnose(b, raw, p)
            if not d:
                continue
            k = d["phone"] or d["key"]
            if k not in best or d["read_on"] >= best[k]["read_on"]:
                best[k] = d
    return list(best.values()), notes


def texts_for(d: dict) -> list[str]:
    """Review texts for the quote check. Re-read from the capture at build time; a missing capture
    fails closed (nobody can prove the draft doesn't quote it)."""
    if d.get("_texts") is not None:
        return d["_texts"]
    p = Path(d.get("raw") or "")
    raw = json.loads(p.read_text(encoding="utf-8"))
    for b in raw.get("businesses") or []:
        if (common.phone10(b.get("phone", "")) or common.norm_key(b.get("name", ""))) == (d.get("phone") or d.get("key")):
            return [str(r.get("text") or "") for r in b.get("low_reviews", [])]
    raise Refused(f"capture {p.name} no longer holds {d.get('business')!r}")


# ------------------------------------------------------------------ the pipeline side

def log_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def emailed(audit: Path, rows: list[dict]) -> set[str]:
    out: set[str] = set()
    if audit.exists():
        for line in audit.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("decision") in TX and r.get("to"):
                out.add(str(r["to"]).strip().lower())
    for r in rows:
        if (r.get("event") or "").strip() == "email-sent":
            m = re.search(r"to=([^;\s]+)", r.get("notes") or "")
            if m:
                out.add(m.group(1).strip().lower())
    return out


class Book:
    """deals.json indexed the three ways a Maps listing can name a lead: phone, name, site domain."""

    def __init__(self, deals_path: Path, log: list[dict]):
        try:
            raw = json.loads(deals_path.read_text(encoding="utf-8-sig"))
        except Exception as e:
            raise Refused(f"deals.json unreadable: {e}")
        self.deals = [x for x in (raw.get("deals") if isinstance(raw, dict) else raw) or [] if isinstance(x, dict)]
        self.by_phone, self.by_key, self.by_site, self.by_title = {}, {}, {}, {}
        for x in self.deals:
            ch = x.get("channels") if isinstance(x.get("channels"), dict) else {}
            p = common.phone10(str(ch.get("phone") or ""))
            if p:
                self.by_phone.setdefault(p, x)
            k = common.norm_key(x.get("title", ""))
            if k:
                self.by_key.setdefault(k, x)
            dom = domain(str(ch.get("email") or ""))
            if dom and dom not in FREEMAIL:
                self.by_site.setdefault(dom, x)
            self.by_title.setdefault(_key(x.get("title")), x)
        # A response on record = some stage-change out of the open stages, ever (send_cdp's rule).
        self.responded: dict[str, str] = {}
        for r in log:
            to_stage = (r.get("to_stage") or "").strip().lower()
            if (r.get("event") or "").strip() == "stage-change" and to_stage and to_stage not in OPEN_STAGES:
                self.responded[_key(r.get("company"))] = f"{to_stage} on {r.get('date')}"

    def match(self, d: dict) -> tuple[dict | None, str]:
        if d["phone"] and d["phone"] in self.by_phone:
            return self.by_phone[d["phone"]], "phone"
        if d["key"] and d["key"] in self.by_key:
            return self.by_key[d["key"]], "name"
        if d["site"] and d["site"] in self.by_site:
            return self.by_site[d["site"]], "site domain"
        return None, ""


def first_name(subtitle: str) -> str:
    who = (subtitle or "").split("·")[0].strip()
    head = re.sub(r"[^A-Za-z'\-]", " ", who).split()
    return head[0] if head and len(head[0]) > 1 and head[0].lower() not in {"the", "owner", "team"} else ""


def eligible(d: dict, book: Book, verified: dict[str, str], supp: set[str], sent: set[str],
             allow_role: bool) -> tuple[dict | None, str]:
    """(seed, '') when cruise may write this lead a first touch, else (None, why not)."""
    if d["thin"]:
        return None, f"thin: {d['count']} {d['leak']} review, none from the last year"
    deal, how = book.match(d)
    if not deal:
        return None, "not in the pipeline (reviewmine stages only; promote with run.py --from-raw <raw> --promote N)"
    slug, stage = str(deal.get("id")), str(deal.get("stage") or "").strip().lower()
    if stage not in OPEN_STAGES:
        return None, f"stage {stage or 'blank'}: lambo owns it"
    if _key(deal.get("title")) in book.responded:
        return None, f"a response is on record ({book.responded[_key(deal.get('title'))]})"
    ch = deal.get("channels") if isinstance(deal.get("channels"), dict) else {}
    own = str(ch.get("email") or "").strip().lower()
    addrs = [a for a, s in verified.items() if s == slug]
    to = own if own in addrs else (sorted(addrs)[0] if addrs else "")
    if not to:
        return None, "no verified email (bosch finds it, dyno must pass the email check)"
    if to in supp:
        return None, "address is suppressed"
    if to in sent:
        return None, "already emailed: the next touch is a follow-up (os/auctus/outbound/followups)"
    if to.split("@")[0] in gate.ROLE_LOCALPARTS and not allow_role:
        return None, f"role inbox {to.split('@')[0]}@ (4 of the 5 bounces on 10-20 were role inboxes)"
    name = first_name(str(deal.get("subtitle") or ""))
    if not name:
        return None, "no named decision-maker to write to"
    seed = {
        "lead_slug": slug, "to": to, "recipient_name": str(deal.get("subtitle") or "").split("·")[0].strip(),
        "first_name": name, "company": deal.get("title", ""), "matched_on": how,
        "subject": "", "body": "",
        "template": f"diag-{d['leak']}", "touch": "1",
        "fact": {"text": d["opener"], "source_url": d["maps_url"], "read_on": d["read_on"]},
        "diagnosis": {k: d[k] for k in ("business", "phone", "key", "leak", "count", "recent", "low_n", "unanswered",
                                         "other_leaks", "opener", "question", "fix", "trade", "area", "read_on", "raw")},
    }
    return seed, ""


# ------------------------------------------------------------------ seed

def brief(batch: str, out: Path, seeds: list[dict], skipped: list[tuple[str, str]], notes: list[str]) -> str:
    L = [f"# cruise first touches, diagnosis-first: {batch}", "",
         f"Built {today()} by os/auctus/reviewmine/first_touch.py from reviewmine's saved captures. "
         "DRAFT seeds: nothing here is written, authorized, queued or sent.", "",
         "**How to write each one.** Greeting, then the opener sentence exactly as given (the gate's `fact` "
         "vouches for that line, so it is checked verbatim). Then one plain line on who you are and the one thing "
         "you'd set up against that leak. Then the one question. That's the email: one leak, one question, under "
         "120 words, no review quoted back at them (they know their reviews), no day/time ask (that's touch 2), "
         "no footer (the runner adds it). Write it to that owner from that business's facts; two owners in the "
         "same trade and town will compare notes, and the voice gate measures that.", "",
         "**Then run** `py -3 -I os/auctus/reviewmine/first_touch.py build " + rel(out) + "`. "
         "It writes outbox.json (passing) and held.json (failing, with reasons). Fix held drafts by rewriting, "
         "never by padding.", "",
         "**Strong signal.** A count of reviews naming a call-handling or scheduling failure is a dated, "
         "firm-specific signal under the 11-12 rule (documented call-handling complaints kept Lanzo Plumbing).", ""]
    for i, s in enumerate(seeds, 1):
        g = s["diagnosis"]
        others = ", ".join(f"{k} {v}" for k, v in g["other_leaks"].items()) or "none"
        L += [f"## {i}. {s['company']} ({s['first_name']})", "",
              f"- **To:** {s['to']} · lead `{s['lead_slug']}` (matched on {s['matched_on']})",
              f"- **Leak:** {g['leak']}, {g['count']} of {g['low_n']} low reviews, {g['recent']} in the last year, "
              f"{g['unanswered']} leak reviews unanswered. Other leaks (don't name them): {others}",
              f"- **Opener (verbatim):** {g['opener']}",
              f"- **The one question:** {g['question']}",
              f"- **What you'd set up against it:** {g['fix']}",
              f"- **Source:** {s['fact']['source_url']} (read {g['read_on']}) · template `{s['template']}`", ""]
    if skipped:
        L += ["## Diagnosed but not emailable", "", "| Business | Why not |", "|---|---|"]
        L += [f"| {b} | {why} |" for b, why in skipped]
        L.append("")
    if notes:
        L += ["## Captures", ""] + [f"- {n}" for n in notes] + [""]
    return "\n".join(L)


def cmd_seed(a) -> int:
    paths = raw_paths(a.raw)
    if not paths:
        raise Refused(f"no reviewmine captures in {RM.RAW} (run os/auctus/reviewmine/run.py first)")
    diags, notes = load_diagnoses(paths)
    rows = log_rows(LOG)
    book = Book(DEALS, rows)
    verified = gate.load_verified_recipients("auctus")
    supp = gate.load_suppression()
    sent = emailed(AUDIT, rows)
    seeds, skipped = [], []
    for d in sorted(diags, key=lambda d: (-d["recent"], -d["count"])):
        s, why = eligible(d, book, verified, supp, sent, a.allow_role)
        if s:
            seeds.append(s)
        else:
            skipped.append((f"{d['business']} ({d['area']}, {d['leak']} {d['count']}/{d['low_n']})", why))
    print(f"captures: {len(paths)} · diagnosed businesses: {len(diags)} · emailable now: {len(seeds)}")
    for b, why in skipped:
        print(f"  skip {b}: {why}")
    for n in notes:
        print(f"  note {n}")
    if not seeds:
        print("nothing to seed: no batch folder written.")
        return 0
    batch = f"{a.date or today()}-reviewmine-diagnosis"
    out = (Path(a.out) if a.out else CRUISE) / batch
    out.mkdir(parents=True, exist_ok=True)
    sp = out / "seeds.json"
    if sp.exists():  # keep anything cruise already wrote
        old = {m["lead_slug"]: m for m in json.loads(sp.read_text(encoding="utf-8")).get("messages", [])}
        for s in seeds:
            if s["lead_slug"] in old:
                s["subject"], s["body"] = old[s["lead_slug"]].get("subject", ""), old[s["lead_slug"]].get("body", "")
    sp.write_text(json.dumps({"batch_id": batch, "lane": "auctus", "built_at": today(), "touch": "1",
                              "status": "SEEDS. cruise writes subject + body per message, then runs first_touch.py build. "
                                        "Not authorized, not queued, not sent.",
                              "messages": seeds}, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "brief.md").write_text(brief(batch, out, seeds, skipped, notes), encoding="utf-8")
    print(f"wrote {rel(sp)} and brief.md ({len(seeds)} lead(s)). Next: cruise writes the bodies, then build.")
    return 0


# ------------------------------------------------------------------ build

def footer(cfg: dict) -> str:
    """The runner's footer (bin/outbound/auctus_autosend.py footer()), so the pre-check sees what the gate sees."""
    return ("\n\nIf you'd rather not hear from me, reply stop and I won't write again."
            f"\n{cfg['physical_address']}")


def paragraphs(body: str) -> list[str]:
    ps = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    if ps and len(words(ps[0])) <= 3:  # "Mike,"
        ps = ps[1:]
    return ps


def diagnosis_problems(m: dict, texts: list[str]) -> list[str]:
    """The diagnosis-first rules. Each failure is reported; nothing is fixed for cruise."""
    out: list[str] = []
    body, g = str(m.get("body") or ""), m.get("diagnosis") or {}
    op = str((m.get("fact") or {}).get("text") or "")
    ps = paragraphs(body)
    if not op or op not in body:
        out.append("the opener sentence is not in the body verbatim")
    elif not ps or op not in ps[0]:
        out.append("the opener is not the first paragraph after the greeting (open with the diagnosis)")
    if FOOTER_RE.search(body):
        out.append("body carries a footer or opt-out line; the runner adds it")
    q = body.count("?")
    if q != 1:
        out.append(f"{q} question marks; ask the one question and nothing else (the day/time ask is touch 2)")
    named = set(C.classify(body)["buckets"]) & set(C.CORE)
    extra = sorted(named - {g.get("leak")})
    if extra:
        out.append(f"names a second leak ({', '.join(extra)}); one leak per email")
    if any(ch in body for ch in QUOTES):
        out.append("quotation marks in the body; never quote their reviews back at them")
    # The opener is computed here, not taken from a review, so it is left out of the comparison.
    bw = " ".join(words(body.replace(op, " ") if op else body))
    for t in texts:
        tw = words(t)
        for i in range(len(tw) - QUOTE_RUN + 1):
            run_ = " ".join(tw[i:i + QUOTE_RUN])
            if f" {run_} " in f" {bw} ":
                out.append(f"{QUOTE_RUN}+ words copied from a captured review ('{run_}'); say it in your own words")
                break
        else:
            continue
        break
    return out


def cmd_build(a) -> int:
    d = Path(a.batch)
    sp = d / "seeds.json"
    if not sp.exists():
        raise Refused(f"{rel(sp)} not found; run seed first")
    seeds = json.loads(sp.read_text(encoding="utf-8"))
    batch = str(seeds.get("batch_id") or d.name)
    msgs = seeds.get("messages") or []
    written = [m for m in msgs if str(m.get("subject") or "").strip() and str(m.get("body") or "").strip()]
    waiting = [m for m in msgs if m not in written]
    if not written:
        print(f"{len(waiting)} seed(s), none written yet. cruise writes subject + body first.")
        return 0
    cfg = gate.load_config()
    addr = str(cfg["physical_address"])
    supp = gate.load_suppression()
    verified = gate.load_verified_recipients("auctus")
    sent = emailed(AUDIT, log_rows(LOG))
    with_footer = [str(m["body"]).rstrip() + footer(cfg) for m in written]
    shares = batch_boilerplate(with_footer, addr, history=gate.recent_bodies())
    passed, held = [], []
    for i, m in enumerate(written):
        reasons = []
        try:
            reasons += diagnosis_problems(m, texts_for(m.get("diagnosis") or {}))
        except Exception as e:
            reasons.append(f"cannot check for quoted review text ({type(e).__name__}: {e}); held")
        reasons += [f"reads like AI: {v}" for v in check_voice(str(m["subject"]), with_footer[i], addr)]
        if shares[i] > MAX_BATCH_SHARE:
            reasons.append(f"reads like AI: {shares[i]:.0%} shared with this batch and recent sends (max {MAX_BATCH_SHARE:.0%})")
        probe = {**m, "body": with_footer[i]}
        ok, gate_reasons, _ = gate.check_message(probe, i, cfg, supp, verified)
        reasons += [f"send gate: {r}" for r in gate_reasons]
        if str(m.get("to", "")).lower() in sent:
            reasons.append("send gate: address already emailed (touch 2 is a follow-up)")
        out = {k: m[k] for k in ("lead_slug", "to", "subject", "body", "template", "touch", "fact")}
        (held if reasons else passed).append({**out, "reasons": reasons} if reasons else out)
    print(f"batch {batch}: {len(passed)} pass, {len(held)} held, {len(waiting)} not written yet")
    for h in held:
        print(f"  HELD {h['to']}")
        for r in h["reasons"]:
            print(f"     - {r}")
    if a.dry_run:
        print("dry run: nothing written.")
        return 3 if held else 0
    status = ("DRAFT. Diagnosis-first first touches (os/auctus/reviewmine/first_touch.py). Not in "
              "bin/outbound/autosend-queue.json; bin/outbound/KILLSWITCH is down since 2026-10-27. "
              "Footer added by the runner.")
    if passed:
        (d / "outbox.json").write_text(json.dumps({"batch_id": batch, "lane": "auctus", "built_at": today(),
                                                   "touch": "1", "campaign": "reviewmine-diagnosis",
                                                   "status": status, "messages": passed},
                                                  indent=2, ensure_ascii=False), encoding="utf-8")
    hp = d / "held.json"
    if held:
        hp.write_text(json.dumps({"batch_id": batch, "messages": held}, indent=2, ensure_ascii=False), encoding="utf-8")
    elif hp.exists():
        hp.unlink()
    if passed and not a.no_log:
        n = log_drafted(LOG, d / "outbox.json", passed, {m["lead_slug"]: m.get("company", "") for m in written})
        print(f"log.csv: {n} drafted row(s) appended")
    print(f"wrote {rel(d / 'outbox.json') if passed else '(no outbox: nothing passed)'}"
          + (f" and {rel(hp)}" if held else ""))
    return 3 if held else 0


def log_drafted(path: Path, outbox: Path, passed: list[dict], titles: dict[str, str]) -> int:
    """cruise's ledger rule: <date>,<company title>,drafted,,cruise,,cruise,<draft path>. Once per company+path."""
    note = rel(outbox)
    have = {(_key(r.get("company")), r.get("notes")) for r in log_rows(path) if (r.get("event") or "") == "drafted"}
    rows = []
    for m in passed:
        title = titles.get(m["lead_slug"]) or m["lead_slug"]
        if (_key(title), note) in have:
            continue
        rows.append([today(), title, "drafted", "", "cruise", "", "cruise", note])
    if not rows:
        return 0
    raw = path.read_bytes() if path.exists() else b""
    nl = "\r\n" if b"\r\n" in raw[:4000] else "\n"
    with path.open("a", encoding="utf-8", newline="") as fh:
        if raw and not raw.endswith(nl.encode()):
            fh.write(nl)
        w = csv.writer(fh, lineterminator=nl)
        for r in rows:
            w.writerow(r)
    return len(rows)


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
        except Exception:
            pass
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("seed", allow_abbrev=False)
    s.add_argument("--raw", nargs="*", default=[], help="reviewmine raw capture(s); default: every saved run")
    s.add_argument("--date", help="batch date (default today)")
    s.add_argument("--out", help="parent folder for the batch (default areas/auctus/cruise)")
    s.add_argument("--allow-role", action="store_true", help="keep role inboxes (info@, office@ ...); off by default")
    b = sub.add_parser("build", allow_abbrev=False)
    b.add_argument("batch", help="the batch folder seed wrote")
    b.add_argument("--dry-run", action="store_true")
    b.add_argument("--no-log", action="store_true", help="don't append drafted rows to log.csv")
    a = ap.parse_args(argv)
    try:
        return cmd_seed(a) if a.cmd == "seed" else cmd_build(a)
    except (Refused, gate.Denied) as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
