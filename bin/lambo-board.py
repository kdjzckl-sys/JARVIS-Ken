#!/usr/bin/env python3
"""Regenerate areas/auctus/lambo/board.md from deals.json. Deterministic, no LLM.

board.md is a pure projection of deals.json — funnel counts, the active deals by
stage, and the stale/needs-action set. Every field is already in the JSON; there
is no judgement to make, so there is nothing for a model to add.

Why this exists as a script: lambo's board regen was dispatched as an LLM task
and timed out three times (2026-06-29, 2026-07-14, 2026-07-29 "timed out after
420s"). Reading an 800KB JSON file and re-emitting it as markdown is thousands of
tokens of transcription with a hard 420s wall in front of it — the model was
being asked to do by hand what a loop does in 40ms, and lambo has never once
completed a logged run. The 2026-07-29 dispatch stacked three jobs (board regen +
reply sweep + intent scoring) behind that same wall, so the regen consumed the
budget and the other two never ran either.

Splitting it out means the LLM legs (reply triage, intent scoring) get the whole
timeout to themselves, and the board is always current regardless.

Usage:
    python bin/lambo-board.py            # rewrite board.md
    python bin/lambo-board.py --check    # exit 1 if board.md is out of date
    python bin/lambo-board.py --stdout   # print, don't write

Notes are copied VERBATIM from deals.json. Some carry mojibake ("Â·" where a "·"
was written through a cp1252 round-trip) — that corruption is in the source data
and fixing it here would mask it. Fix it at the writer, not the projection.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEALS = REPO_ROOT / "areas" / "auctus" / "lambo" / "deals.json"
BOARD = REPO_ROOT / "areas" / "auctus" / "lambo" / "board.md"

# Funnel order. Anything in deals.json outside this list still gets counted and
# rendered — appended in first-seen order — so a new stage can never silently
# vanish from the board.
STAGE_ORDER = ["sourced", "contacted", "proposal", "negotiation", "won", "lost"]

# "sourced" is the BMW backlog: hundreds of untouched leads. Listing them
# individually is what made the old board 11KB of noise. Counted, not enumerated.
BULK_STAGES = {"sourced"}
CLOSED_STAGES = {"won", "lost"}

# Days without a touch before an active deal is called stale on the board.
STALE_DAYS = 10

# Needs-Action is a work order, not an inventory. Every `contacted` lead that
# BMW dumped in on the same day goes stale on the same day, so an uncapped list
# is 150 identical lines and Kenneth reads none of them. Show the best N by
# qualification score and state the remainder as a count — the full set is one
# `--stdout` away and the funnel above already carries the total.
MAX_STALE_LISTED = 10

# Stage urgency, mirroring the /pipeline board's work-rank engine. Ranking stale
# deals by qualification score ALONE buried Stanton — the only proposal in the
# pipeline, 44 days cold — beneath a hundred never-contacted leads that happened
# to score two points higher. A live proposal going quiet is the most expensive
# thing on this board; a cold lead going quiet costs nothing. Weight dominates
# the fit score (spread 0-50) so a later stage always sorts first.
STAGE_URGENCY = {"negotiation": 300, "proposal": 200, "contacted": 0}


INTENT_SCORES = REPO_ROOT / "areas" / "auctus" / "intent" / "scores.json"


def load_deals() -> dict:
    # utf-8-sig: a PowerShell writer previously stamped a BOM onto this file and
    # a plain utf-8 read threw, which emptied the store and wiped phone_verified
    # on the CSV rebuild. Never read this file without stripping the BOM.
    data = json.loads(DEALS.read_text(encoding="utf-8-sig"))
    return overlay_intent(data)


def overlay_intent(data: dict) -> dict:
    """Fold the intent layer's sidecar (bin/intent/) into the in-memory deals.

    Display-only, exactly like the UI overlay in lib/intentScores.ts: it is never
    written back. The sidecar exists because writing qual.intent into deals.json
    makes the BMW ingest treat the deal as hand-qualified and stop refreshing it.

    A missing, half-written, or malformed sidecar is a silent no-op -- the board
    must render with no intent layer at all.
    """
    try:
        scores = json.loads(INTENT_SCORES.read_text(encoding="utf-8-sig"))
        leads = scores.get("leads") or {}
    except Exception:
        return data
    for d in data.get("deals") or []:
        row = leads.get(d.get("id"))
        if not row or not row.get("intent"):
            continue
        q = d.get("qual") or {}
        if q.get("intent"):
            continue  # a human-set intent always wins
        intent = int(row["intent"])
        score = max(0, min(100, int(q.get("fit") or 0) + intent))
        q["intent"] = intent
        q["score"] = score
        q["band"] = "hot" if score >= 70 else ("warm" if score >= 40 else "cold")
        comps = row.get("components") or []
        q["intent_top"] = comps[0]["type"] if comps else ""
        d["qual"] = q
    return data


def parse_day(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value)[:10]).date()
    except ValueError:
        return None


def days_stale(deal: dict, today: date) -> int | None:
    """Days since the last touch, or None if the deal has no dated activity."""
    day = parse_day(deal.get("updated")) or parse_day(deal.get("created"))
    if day is None:
        return None
    return (today - day).days


def contact_line(deal: dict) -> str:
    ch = deal.get("channels") or {}
    bits = []
    if ch.get("email"):
        bits.append(f"email {ch['email']}")
    if ch.get("phone"):
        bits.append(f"phone {ch['phone']}")
    return " · ".join(bits)


def qual_label(deal: dict) -> str:
    q = deal.get("qual") or {}
    band = q.get("band") or "?"
    if q.get("disqualified"):
        band = "DQ"
    top = q.get("intent_top")
    why = f" via {top}" if top and q.get("intent") else ""
    return f"{band} (fit {q.get('fit', 0)} / intent {q.get('intent', 0)}{why})"


def deal_line(deal: dict) -> str:
    parts = [f"**{deal.get('title', '(untitled)')}** — {qual_label(deal)}"]
    contacts = contact_line(deal)
    if contacts:
        parts.append(contacts)
    return "* " + " · ".join(parts)


def ordered_stages(deals: list[dict]) -> list[str]:
    seen = [s for s in STAGE_ORDER if any(d.get("stage") == s for d in deals)]
    for d in deals:
        s = d.get("stage") or "(no stage)"
        if s not in seen:
            seen.append(s)
    return seen


def render(store: dict, today: date) -> str:
    deals = store.get("deals") or []
    stages = ordered_stages(deals)
    by_stage: dict[str, list[dict]] = {s: [] for s in stages}
    for d in deals:
        by_stage.setdefault(d.get("stage") or "(no stage)", []).append(d)

    active = [d for d in deals
              if d.get("stage") not in BULK_STAGES and d.get("stage") not in CLOSED_STAGES]
    backlog = sum(len(by_stage.get(s, [])) for s in BULK_STAGES)

    out: list[str] = []
    out.append("[auctus · board mode]")
    out.append("")
    out.append(
        f"_Generated {today.isoformat()} by `bin/lambo-board.py` from deals.json "
        f"(updated {store.get('updated', 'unknown')}, {len(deals)} tracked leads). "
        "Deterministic projection — edit deals.json, not this file._"
    )
    out.append("")

    out.append("## Funnel")
    for s in stages:
        out.append(f"* **{s}**: {len(by_stage.get(s, []))}")
    out.append("")
    out.append(f"Active (workable): **{len(active)}** · Sourced backlog (not yet contacted): **{backlog}**")
    out.append("")

    # ── Needs action ────────────────────────────────────────────────────────
    # Stale = an active deal past STALE_DAYS with no future next_touch booked.
    # Overdue = a next_touch date that has already passed. Both are derived, so
    # this section can never drift from the data the way hand-written prose did.
    stale, overdue = [], []
    for d in active:
        nt = parse_day(d.get("next_touch"))
        if nt is not None and nt < today:
            overdue.append((d, (today - nt).days))
            continue
        age = days_stale(d, today)
        if nt is None and age is not None and age >= STALE_DAYS:
            stale.append((d, age))
    # Overdue first and never truncated — a booked next_touch that passed is a
    # commitment Kenneth made, not a backlog item. Stale ranks by qualification
    # score (best lead first), age as the tiebreak, then caps.
    overdue.sort(key=lambda x: -x[1])

    def stale_rank(item: tuple[dict, int]) -> tuple[int, int, int]:
        d, age = item
        urgency = STAGE_URGENCY.get(d.get("stage") or "", 0)
        score = (d.get("qual") or {}).get("score") or 0
        return (-(urgency + score), -age, 0)

    stale.sort(key=stale_rank)

    out.append("## ⚠ Needs Action")
    if not overdue and not stale:
        out.append("* Nothing overdue or stale.")
    for d, n in overdue:
        out.append(
            f"* **{d.get('title')}** — *{d.get('stage')}*, next_touch {d.get('next_touch')} "
            f"is **{n}d overdue**. {d.get('next_action') or 'No next action set.'}"
        )
    for d, n in stale[:MAX_STALE_LISTED]:
        out.append(
            f"* **{d.get('title')}** — *{d.get('stage')}*, {qual_label(d)}, **{n} days stale** "
            f"(last touch {d.get('updated') or d.get('created') or '?'}, no next_touch set). "
            f"{d.get('next_action') or 'No next action set.'}"
        )
    if len(stale) > MAX_STALE_LISTED:
        rest = stale[MAX_STALE_LISTED:]
        oldest = max(n for _, n in rest)
        out.append(
            f"* _…and **{len(rest)}** more stale active deals (up to {oldest}d), "
            "ranked below. None has a next_touch booked._"
        )
    out.append("")

    # ── Per-stage detail ────────────────────────────────────────────────────
    for s in stages:
        rows = by_stage.get(s, [])
        if not rows:
            continue
        if s in BULK_STAGES:
            out.append(f"## Sourced backlog ({len(rows)})")
            out.append(
                "Not individually listed — BMW-sourced leads awaiting a first touch "
                "(they move to Contacted on outreach). Full detail in deals.json; "
                "ranked call order in cold-call-queue.csv."
            )
            out.append("")
            continue
        out.append(f"## {s.title()} ({len(rows)})")
        # Highest qualification score first: the board should read as a work
        # order, not an import order.
        rows = sorted(rows, key=lambda d: -((d.get("qual") or {}).get("score") or 0))
        for d in rows:
            out.append(deal_line(d))
            if s not in ("contacted",) and d.get("notes"):
                out.append(f"  * {d['notes']}")
        out.append("")

    return "\n".join(out).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="exit 1 if board.md differs from the projection (write nothing)")
    ap.add_argument("--stdout", action="store_true", help="print instead of writing")
    args = ap.parse_args()

    # The board carries non-cp1252 characters (⚠, ·). A Windows console defaults
    # to cp1252 and would UnicodeEncodeError on --stdout / --check output — the
    # file write below is explicitly utf-8 and was never affected.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    if not DEALS.exists():
        print(f"deals.json not found: {DEALS}", file=sys.stderr)
        return 2
    store = load_deals()
    text = render(store, date.today())

    if args.stdout:
        sys.stdout.write(text)
        return 0

    current = BOARD.read_text(encoding="utf-8-sig") if BOARD.exists() else ""
    if args.check:
        # Ignore the generated-on date line so a same-content board on a new day
        # isn't reported as drift.
        strip = lambda t: "\n".join(l for l in t.splitlines() if not l.startswith("_Generated "))
        if strip(current) == strip(text):
            print("board.md up to date")
            return 0
        print("board.md is STALE — run `python bin/lambo-board.py`", file=sys.stderr)
        return 1

    # Atomic replace: the cockpit polls this file and a torn read would render a
    # half board. Same discipline as StatusBus._flush and writeDeals.
    tmp = BOARD.with_suffix(".md.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(BOARD)
    deals = store.get("deals") or []
    print(f"board.md regenerated: {len(deals)} deals, {len(text.splitlines())} lines")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
