"""Follow-ups 2-5: the emails after the first one, written per lead and saved as replies in the original thread.

Kenneth, 2026-11-20: "the system i meant is for the outreach to have multiple emails after the first email to
get them to work with Auctus". Each follow-up has one job (sequence.json):

  2  day 2   the bump        one question about where their customers wait, a day and a time
  3  day 3   who owns this   if it sits with someone else, ask for the name
  4  day 5   the value       offer the Four Leaks playbook for their industry (offered, never attached)
  5  day 7   the math        three numbers that size the leak, the worksheet offered
  6  day 8   the offer       what working together looks like: a fixed-fee diagnostic, credited to the build
  7  day 10  the close-out   stop, and leave a one-word way back ("leaks")
  (business days. Kenneth 2026-11-20: "7 calls, 7 emails until i give up", emails inside two weeks.
   Days live in cadence.json, copy in sequence.json.)

Class C: no model, no network, no send path. Reads the day's desk (desk/<date>.json, built by desk.py), so the
cadence, the caps and every stop rule (reply, bounce, opt-out, not interested) are applied once, in desk.py.
Writes followups/<date>.json (the outbox followup_drafts.ps1 saves to SHU Outlook Drafts) and a readable
followups/<date>.md. The footer (postal address + opt-out, as on Kenneth's approved first emails) is added by the
PowerShell step from bin/outbound/gate.config.json, so the address never lands in these files.

  py -3 -I os/auctus/outreach/followup.py                      # the next business day's desk
  py -3 -I os/auctus/outreach/followup.py --date 2026-11-23
  powershell -NoProfile -File os\\auctus\\outreach\\followup_drafts.ps1 -File os\\auctus\\outreach\\followups\\2026-11-23.json -Create
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import itertools
import json
import re
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SEQ = HERE / "sequence.json"
OUTDIR = HERE / "followups"
TOUCH2 = REPO / "os" / "auctus" / "outbound" / "followups" / "touch2-drafts.json"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


D = _load("desk", HERE / "desk.py")
sys.path.insert(0, str(REPO / "bin" / "outbound"))
import human_voice as HV  # noqa: E402

MAX_SHARE = HV.MAX_BATCH_SHARE
TITLES = {"dr", "dr.", "mr", "mr.", "ms", "ms.", "mrs", "mrs.", "prof", "prof."}
PT_STATES = {"CA", "WA", "OR", "NV"}


def pick(seq: list, key: str, salt: int = 0):
    return seq[(zlib.crc32(key.encode()) + salt) % len(seq)]


def first_name(dm: str) -> str:
    dm = (dm or "").strip()
    if not dm or dm.lower() in {"owner", "unknown"} or "unconfirmed" in dm.lower():
        return ""
    nick = re.search(r'["“]([A-Za-z]+)["”]', dm)
    if nick:
        return nick.group(1)
    parts = [p for p in re.split(r"[\s;,]+", dm) if p]
    parts = [p for p in parts if p.lower() not in TITLES]
    return parts[0] if parts else ""


def greeting(row: dict) -> str:
    g = ((row.get("thread") or {}).get("greeting") or "").strip()
    if g:
        return g                                  # the exact line the first email used: "Hi Dr. Friedman,"
    f = first_name(row.get("dm", ""))
    return f"Hi {f}," if f else "Hi,"


def when_phrase(last_sent: str, send_on: dt.date) -> str:
    try:
        d = dt.date.fromisoformat(last_sent[:10])
    except ValueError:
        return "last week"
    if d.isocalendar()[:2] == send_on.isocalendar()[:2]:
        return D.WEEKDAYS[d.weekday()].title()        # "my note from Tuesday"
    if (send_on - d).days <= 13 and d.isocalendar()[1] == (send_on - dt.timedelta(days=7)).isocalendar()[1]:
        return "last week"
    return "earlier this month" if d.month == send_on.month else "a few weeks ago"


def ask_days(send_on: dt.date, skip: set[str]) -> tuple[str, str]:
    out, d = [], send_on
    while len(out) < 2:
        d = D.bday_add(d, 1)
        if d.isoformat() not in skip:
            out.append(d)
    return tuple(D.WEEKDAYS[x.weekday()].title() for x in out)


def sector_for(row: dict, seq: dict, deal: dict | None) -> str:
    text = " ".join(str(x or "") for x in (row.get("company"), (deal or {}).get("source"), (deal or {}).get("subtitle")))
    notes = str((deal or {}).get("notes") or "")[:400]      # the analyst's first line names the business type
    local = [(k, s) for k, s in seq["sectors"].items() if isinstance(s, dict) and s.get("match")]
    for key, sec in local:                                    # 1) what the company IS: name, source, title line
        if re.search(sec["match"], text, re.I):
            return key
    try:
        R = _load("render", REPO / "os" / "auctus" / "playbook" / "render.py")
        lead = R.find_lead(row["id"]) or R.find_lead(row.get("company", "")) or {}
        s = R.match_sector(lead) if lead else None
        # the 11-20 second draft split two editions; their email copy stays on the parent industry's wording
        alias = {"home-services": "construction", "law-firms": "professional-services-distribution",
                 "accounting-firms": "professional-services-distribution",
                 "distribution": "professional-services-distribution"}
        slug = alias.get(s["slug"], s["slug"]) if s else ""
        if slug in seq["sectors"]:
            return slug
    except Exception:
        pass
    for key, sec in local:                                    # 3) only then the analyst notes ("landlord", "HOA")
        if re.search(sec["match"], notes, re.I):
            return key
    return "default"


def candidates(step: int, row: dict, sec_key: str, seq: dict, send_on: dt.date) -> list[str]:
    """Every body this step's layouts x parts x sector questions can make for this lead, in a stable order."""
    st = seq["steps"][str(step)]
    sec = dict(seq["sectors"][sec_key])
    if sec_key == "title-escrow" and "escrow" in row.get("company", "").lower():
        sec["noun"] = sec.get("noun_escrow", sec["noun"])
    key = f"{row['id']}:{step}"
    d1, d2 = ask_days(send_on, set(seq.get("ask_skip_days", [])))
    times = seq["ask_times"]["PT" if row.get("state") in PT_STATES else "ET"]
    base = {k: v for k, v in sec.items() if isinstance(v, str)}
    base.update({"d1": d1, "d2": d2, "time": pick(times, key),
                 "when": when_phrase((row.get("thread") or {}).get("last_sent", ""), send_on),
                 "link": ""})
    names = list(st["parts"])
    # a part that names another part ("{four}" inside "frame") is filled after it
    allp = tuple(names)                    # (list.sort empties `names` while it runs)
    refs = lambda n: any("{" + o + "}" in v for v in st["parts"][n] for o in allp if o != n)
    names.sort(key=refs)
    pools = [st["parts"][n] for n in names]
    out = []
    for layout in st["layouts"]:
        qs = sec["q"] if "{q}" in layout else [""]
        for q in qs:
            for combo in itertools.product(*pools):
                slots = {**base, "q": q}
                for n, v in zip(names, combo):
                    slots[n] = v.format(**slots)       # parts may carry sector slots ({leak3}, {when}, {link})
                text = layout.format(**slots)
                out.append(f"{greeting(row)}\n\n{text}\n\nBest,\nKenneth")
    # stable, lead-specific order so ties don't hand every lead the same first combination
    rot = zlib.crc32(key.encode()) % max(1, len(out))
    return out[rot:] + out[:rot]


def choose(bodies: list[str], batch: list[str], history: list[str]) -> tuple[str | None, float, list[str]]:
    """The body sharing the fewest five-word runs with the batch and the recent history, and passing the voice check."""
    best, best_share, why = None, 2.0, []
    for b in bodies:
        reasons = HV.check_voice("", b)
        if reasons:
            why = reasons
            continue
        share = HV.batch_boilerplate([b] + batch, history=history)[0]
        if share < best_share:
            best, best_share = b, share
            if share == 0:
                break
    return best, best_share, why


def history_bodies(step: int, day: dt.date, days: int, exclude: Path | None = None) -> list[str]:
    """Bodies of the same step already written in the last `days` days (touch-2 board drafts count as step 2)."""
    out = []
    if step == 2:
        try:
            out += [d["body"] for d in json.loads(TOUCH2.read_text(encoding="utf-8-sig")).get("drafts", [])]
        except (OSError, ValueError, KeyError):
            pass
    for p in sorted(OUTDIR.glob("*.json")):
        if exclude and p.resolve() == exclude.resolve():
            continue
        try:
            when = dt.date.fromisoformat(p.stem[:10])
        except ValueError:
            continue
        if not (day - dt.timedelta(days=days) <= when <= day):
            continue
        try:
            out += [d["body"] for d in json.loads(p.read_text(encoding="utf-8")).get("drafts", []) if d.get("step") == step]
        except (OSError, ValueError, KeyError):
            pass
    return out


def build(day: dt.date, only: set[str] | None = None) -> dict:
    seq = json.loads(SEQ.read_text(encoding="utf-8"))
    desk_path = D.OUT / f"{day.isoformat()}.json"
    if not desk_path.exists():
        raise SystemExit(f"no desk for {day}: run `py -3 -I os/auctus/outreach/desk.py --date {day}` first")
    desk = json.loads(desk_path.read_text(encoding="utf-8"))
    deals = {d["id"]: d for d in D.load_json(D.DEALS, {"deals": []})["deals"]}
    out_path = OUTDIR / f"{day.isoformat()}.json"   # a rebuild of the same day is not its own history
    steps = [int(k) for k in seq["steps"] if k.isdigit()]
    hist_by_step = {n: history_bodies(n, day, seq.get("history_days", 30), exclude=out_path) for n in steps}
    drafts, refused, skipped = [], [], []
    for row in desk.get("emails", []):
        m = re.fullmatch(r"email-(\d)", row.get("step", ""))
        if not m or int(m.group(1)) < 2 or m.group(1) not in seq["steps"]:
            continue
        if only and row["id"] not in only:
            continue
        step = int(m.group(1))
        status = row.get("followups") or ""
        th = row.get("thread") or {}
        if status.startswith("DRAFTED"):
            skipped.append({"lead": row["id"], "why": "already drafted"})
            continue
        if not th.get("entry_id") or not row.get("email"):
            skipped.append({"lead": row["id"], "why": "no SHU thread to reply in: write it by hand"})
            continue
        sec = sector_for(row, seq, deals.get(row["id"]))
        batch = [d["body"] for d in drafts if d["step"] == step]
        body, share, why = choose(candidates(step, row, sec, seq, day), batch, hist_by_step[step])
        if body is None or share > MAX_SHARE:
            refused.append({"lead": row["id"], "step": step,
                            "why": why if body is None else [f"closest version still shares {share:.0%} with "
                                                             f"recent follow-ups (max {MAX_SHARE:.0%}): add variants"]})
            continue
        chosen = (body, share)
        drafts.append({"lead": row["id"], "company": row.get("company", ""), "to": row["email"], "step": step,
                       "job": seq["steps"][str(step)]["job"], "sector": sec, "entry_id": th["entry_id"],
                       "conv": th.get("conv", ""), "thread_subject": th.get("subject", ""),
                       "category": f"Auctus follow-up {step}", "body": chosen[0],
                       "sameness": round(chosen[1], 3), "words": len(HV.words(chosen[0]))})
    return {"_about": "Follow-up replies for the desk of this date. Bodies carry no footer: followup_drafts.ps1 adds "
                      "footer_lines with the postal address from bin/outbound/gate.config.json. Nothing here sends.",
            "built": dt.datetime.now(D.ET).isoformat(timespec="minutes"), "for": day.isoformat(),
            "footer_lines": seq["footer"]["lines"], "drafts": drafts, "refused": refused, "skipped": skipped}


def render_md(o: dict) -> str:
    L = [f"# Follow-ups for {o['for']}", "",
         f"{len(o['drafts'])} written, {len(o['refused'])} refused, {len(o['skipped'])} skipped. Saved to SHU Outlook "
         "Drafts as replies in each thread by `followup_drafts.ps1 -Create`. Read, edit, send by hand.", ""]
    for d in o["drafts"]:
        L += [f"## {d['company']} · follow-up {d['step']} ({d['job']})", "",
              f"To {d['to']} · reply in \"{d['thread_subject']}\" · sector {d['sector']} · {d['words']} words · "
              f"sameness {d['sameness']:.0%}", "", "```", d["body"], "", *o["footer_lines"], "```", ""]
    for r in o["refused"]:
        L.append(f"- REFUSED {r['lead']} follow-up {r['step']}: {'; '.join(r['why'])}")
    for s in o["skipped"]:
        L.append(f"- skipped {s['lead']}: {s['why']}")
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", help="desk date (default: next business day)")
    ap.add_argument("--only", help="comma-separated lead ids")
    a = ap.parse_args(argv)
    today = D.et_today()
    day = dt.date.fromisoformat(a.date) if a.date else (today if D.is_bday(today) and dt.datetime.now(D.ET).hour < 12
                                                        else D.bday_add(today, 1))
    o = build(day, set(a.only.split(",")) if a.only else None)
    OUTDIR.mkdir(exist_ok=True)
    (OUTDIR / f"{day.isoformat()}.json").write_text(json.dumps(o, indent=1, ensure_ascii=False) + "\n",
                                                    encoding="utf-8", newline="\n")
    (OUTDIR / f"{day.isoformat()}.md").write_text(render_md(o), encoding="utf-8", newline="\n")
    print(f"follow-ups {day}: {len(o['drafts'])} written · {len(o['refused'])} refused · {len(o['skipped'])} skipped"
          f" -> {OUTDIR / (day.isoformat() + '.md')}")
    for r in o["refused"]:
        print(f"  REFUSED {r['lead']} fu{r['step']}: {'; '.join(r['why'])[:200]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
