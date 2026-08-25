#!/usr/bin/env python3
"""Networking due-queue — what is actually sendable today, and what is blocked.

69 of 121 contacts carry drafts written by extro. They sit in markdown with
dated send gates, evidence blocks and hook-expiry conditions. Nothing reads them
back, so a draft that came due last Tuesday looks identical to one gated to
October, and a hook that expired looks identical to one that is still true.

This reads them back. It sends nothing and writes nothing into contacts/ —
extro is the single writer there per CRM-SPEC.

Draft resolution follows CRM-SPEC exactly, including the ambiguity rule: with
several blockquotes and no `**Subject:**` line, the draft is AMBIGUOUS and is
blocked rather than guessed. Nothing picks which text goes out in Kenneth's name.

Usage:
  python bin/crm/due.py                      # due today + overdue
  python bin/crm/due.py --horizon 14         # include the next 14 days
  python bin/crm/due.py --channel linkedin   # filter by draft channel
  python bin/crm/due.py --out queue.md       # write instead of print
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except Exception:
        pass

REPO = Path(__file__).resolve().parents[2]
CONTACTS = REPO / "areas" / "network" / "contacts"

DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
# Heuristic only: extro writes hook expiry as prose, not a field. A hit is
# surfaced as "verify", never as a hard block — a false positive that makes
# Kenneth re-read one line is cheap; a missed stale claim is not.
EXPIRY_RE = re.compile(r"slips past\s*(\d{4}-\d{2}-\d{2})", re.I)
# Statuses that mean "do not contact again" regardless of any date.
CLOSED = {"declined", "do-not-contact", "dnc", "unsubscribed"}

# A variant whose send condition is machine-checkable: "send only if unsent on
# YYYY-MM-DD or later". extro writes these so a draft survives its own slip —
# the variant replaces a hard date with a relative window. When the condition
# holds, the variant SUPERSEDES the earlier draft rather than competing with it.
VARIANT_RE = re.compile(r"send only if unsent on\s*(\d{4}-\d{2}-\d{2})\s*or later", re.I)

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun",
     "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
# "week of Aug 17", "20 min the week of Aug 17?"
WEEK_OF_RE = re.compile(r"week of\s+([A-Z][a-z]{2,8})\.?\s+(\d{1,2})", re.I)
# A bare "Aug 17" within ask context — meeting language close by.
ASK_DATE_RE = re.compile(
    r"(?:open to|available|free|meet|call|chat|\b\d{1,3}\s*min(?:utes)?\b)"
    r"[^.?!]{0,40}?\b([A-Z][a-z]{2,8})\.?\s+(\d{1,2})\b", re.I)


def to_date(month_word: str, day: str, today: dt.date) -> dt.date | None:
    mo = MONTHS.get(month_word[:3].lower())
    if not mo:
        return None
    try:
        return dt.date(today.year, mo, int(day))
    except ValueError:
        return None


def stale_asks(msg: str, today: dt.date) -> list[str]:
    """Absolute dates in an availability ask that have already passed.

    Only ABSOLUTE dates are checked. Relative windows ("next week", "in the next
    two weeks") are self-healing — they mean whatever they mean on the day the
    message is actually sent, which is the entire reason a variant uses one.
    """
    hits: dict[dt.date, str] = {}
    for rx in (WEEK_OF_RE, ASK_DATE_RE):
        for m in rx.finditer(msg):
            when = to_date(m.group(1), m.group(2), today)
            if not when or when >= today:
                continue
            frag = m.group(0).strip()
            # Both patterns can match one phrase. Key on the resolved date and
            # keep the longer fragment — it carries more of the sentence.
            if when not in hits or len(frag) > len(hits[when]):
                hits[when] = frag
    return [f'"{frag}" — that date passed {(today - w).days} days ago'
            for w, frag in sorted(hits.items())]


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm: dict = {}
    for line in text[3:end].splitlines():
        if not line.strip() or line.lstrip().startswith(("-", "#")):
            continue
        if ":" not in line or line.startswith(" "):
            continue
        k, _, v = line.partition(":")
        fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm


def blockquotes(section: str) -> list[str]:
    """Contiguous runs of '>' lines, joined, in document order."""
    out, cur = [], []
    for line in section.splitlines():
        if line.lstrip().startswith(">"):
            cur.append(line.lstrip()[1:].strip())
        elif cur:
            out.append(" ".join(x for x in cur if x).strip())
            cur = []
    if cur:
        out.append(" ".join(x for x in cur if x).strip())
    return [q for q in out if q]


def resolve_message(section: str) -> tuple[str | None, str | None]:
    """Return (message, problem). CRM-SPEC resolution order, no guessing."""
    quotes = blockquotes(section)
    if not quotes:
        return None, "no blockquote — draft has no message body"
    if len(quotes) == 1:
        return quotes[0], None

    subj_at = section.find("**Subject:**")
    if subj_at == -1:
        return None, (
            f"AMBIGUOUS — {len(quotes)} blockquotes and no **Subject:** line. "
            "Spec blocks this rather than guess which text is the message."
        )
    after = section[subj_at:]
    q_after = blockquotes(after)
    if not q_after:
        return None, "**Subject:** present but no blockquote follows it"
    return q_after[0], None


def channel_of(section: str) -> str:
    m = re.search(r"\*\*Channel:\*\*\s*(.+)", section)
    if not m:
        return "unspecified"
    raw = m.group(1).lower()
    if "linkedin" in raw:
        return "linkedin"
    if "email" in raw or "mail" in raw:
        return "email"
    return raw.strip().rstrip(".")[:40]


def split_drafts(body: str) -> list[tuple[str, str]]:
    """[(label, section_text)] for each '## Draft' heading, in order."""
    heads = [m for m in re.finditer(r"^## Draft\s*(?:—|--|-)?\s*(.*)$", body, re.M)]
    out = []
    for i, m in enumerate(heads):
        end = body.find("\n## ", m.end())
        stop = end if end != -1 else len(body)
        out.append((m.group(1).strip() or "(unlabeled)", body[m.end():stop]))
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Networking due-queue (read-only).")
    ap.add_argument("--horizon", type=int, default=0,
                    help="also include contacts due within N days (default 0)")
    ap.add_argument("--channel", help="filter to a draft channel: linkedin | email")
    ap.add_argument("--out", help="write markdown here instead of printing")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD) for testing")
    args = ap.parse_args(argv)

    if not CONTACTS.is_dir():
        print(f"contacts directory not found: {CONTACTS}", file=sys.stderr)
        return 3

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    horizon = today + dt.timedelta(days=args.horizon)

    due, blocked, closed_n, waiting = [], [], 0, 0

    for path in sorted(CONTACTS.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        fm = parse_frontmatter(text)
        name = fm.get("name") or path.stem

        status = (fm.get("status") or "").lower()
        if status in CLOSED:
            closed_n += 1
            continue

        raw_next = fm.get("next_touch") or fm.get("planned_first_touch") or ""
        m = DATE_RE.search(raw_next)
        if not m:
            blocked.append((name, path, "no next_touch / planned_first_touch date", None))
            continue
        when = dt.date.fromisoformat(m.group())
        if when > horizon:
            waiting += 1
            continue

        drafts = split_drafts(text)
        if not drafts:
            blocked.append((name, path, f"due {when} but has no ## Draft section", when))
            continue

        cand = []
        for label, section in drafts:
            ch = channel_of(section)
            if args.channel and ch != args.channel.lower():
                continue
            msg, problem = resolve_message(section)
            has_evidence = "**Evidence:**" in section
            expiry = EXPIRY_RE.search(section)
            stale = expiry and dt.date.fromisoformat(expiry.group(1)) < today

            if problem:
                blocked.append((name, path, f"[{label}] {problem}", when))
            elif not has_evidence:
                blocked.append((name, path,
                                f"[{label}] no **Evidence:** block — spec forbids queueing", when))
            else:
                cand.append({"name": name, "path": path, "when": when, "label": label,
                             "channel": ch, "msg": msg, "priority": fm.get("priority", "?"),
                             "network": fm.get("network", "?"), "status": status or "?",
                             "first_touch": fm.get("first_touch") or "",
                             "stale": expiry.group(1) if stale else None,
                             # extro's own convention for a figure that is true
                             # only on the date stated. A bare ⚠ is used for
                             # many other caveats, so it is NOT a trigger.
                             "counting": "counting number" in section.lower(),
                             "asks": stale_asks(msg, today),
                             "variant_from": VARIANT_RE.search(label)})

        # Variant supersession. A variant gated to "unsent on DATE or later"
        # replaces every earlier draft for this contact once the gate is met and
        # the contact is genuinely unsent. Otherwise the variant is dropped and
        # the original stands. Either way exactly one draft per contact ships.
        live_variant = None
        for c in cand:
            m = c.pop("variant_from", None)
            if m and not fm.get("first_touch") and today >= dt.date.fromisoformat(m.group(1)):
                live_variant = c
        if live_variant is not None:
            live_variant["supersedes"] = len(cand) - 1
            due.append(live_variant)
        else:
            due.extend(c for c in cand if not VARIANT_RE.search(c["label"]))

    due.sort(key=lambda d: (d["when"], {"high": 0, "medium": 1, "low": 2}.get(d["priority"], 3)))

    L = [f"# Networking queue — {today}", ""]
    overdue = [d for d in due if d["when"] < today]
    L += [f"**{len(due)} sendable** ({len(overdue)} overdue) · "
          f"**{len(blocked)} blocked** · {waiting} scheduled later · {closed_n} closed", ""]
    if args.channel:
        L += [f"Filtered to channel `{args.channel}`.", ""]
    L += ["Nothing here has been sent. Read the message, send it yourself, then let",
          "extro log the touch on its next pass.", "", "---", ""]

    if not due:
        L += ["## Sendable", "", "_Nothing is due._", ""]
    else:
        L += ["## Sendable", ""]
        for d in due:
            flag = " · **OVERDUE**" if d["when"] < today else ""
            fresh = f" · first touch" if not d["first_touch"] else " · follow-up"
            L += [f"### {d['name']} · `{d['channel']}` · due {d['when']}{flag}",
                  "",
                  f"- {d['network']} · priority {d['priority']} · status {d['status']}{fresh}",
                  f"- draft: {d['label']}",
                  f"- file: `{d['path'].relative_to(REPO).as_posix()}`"]
            if d.get("supersedes"):
                L += [f"- supersedes {d['supersedes']} earlier draft(s) — its send "
                      f"condition is met, so this is the one that goes"]
            if d["stale"]:
                L += [f"- **VERIFY FIRST:** the draft says to re-check its claim if it "
                      f"slipped past {d['stale']}. It has. Confirm the seat before sending."]
            if d["counting"]:
                L += ["- **CHECK THE NUMBER:** the draft flags a counting number — true "
                      "only on the date it was written. Re-verify or soften it."]
            for a in d["asks"]:
                L += [f"- **REWRITE THE ASK:** {a}. Sending as-written says you wrote "
                      "this weeks ago and forgot."]
            L += ["", "```", d["msg"], "```", ""]

    if blocked:
        L += ["---", "", "## Blocked", "",
              "Due or undated, but not sendable. Each needs extro to fix the draft.", ""]
        for name, path, why, when in sorted(blocked, key=lambda b: b[0]):
            d = f"due {when} · " if when else ""
            L += [f"- **{name}** — {d}{why}  \n  `{path.relative_to(REPO).as_posix()}`"]
        L += [""]

    doc = "\n".join(L)
    if args.out:
        out = Path(args.out)
        if not out.is_absolute():
            out = REPO / out
        out.write_text(doc, encoding="utf-8")
        print(f"sendable {len(due)} · blocked {len(blocked)} · queue -> {out}")
    else:
        print(doc)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
