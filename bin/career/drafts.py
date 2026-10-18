# -*- coding: utf-8 -*-
"""Export every live application packet to areas/career/drafts/ for Kenneth's review. Class C.

    python bin/career/drafts.py            # (re)generate drafts + README index
    python bin/career/drafts.py --dry-run  # report what would change, write nothing

WHY THIS EXISTS. Packets live inside role files, under the eligibility check and the
referral path, and the queue reproduces only five of them. Kenneth asked (2026-09-03) for
the drafts saved somewhere he can review them. This writes ONE file per live role that has
a packet: the resume to attach (full path), the form answers from profile.yml, and the
packet text verbatim - plus a review block that is HIS and survives regeneration.

WHAT SURVIVES A RERUN. The frontmatter fields `review`, `reviewed_on`, `submitted`,
`submitted_on` and the whole "## Kenneth's review notes" section are read back from the
existing draft before it is rewritten. Everything else is regenerated from the role file,
because the role file is the source and a draft that drifts from it is the bug this lane
keeps finding.

NEVER SUBMITS. Never touches a portal. Writes markdown only.

Python: C:/Users/lionelke/AppData/Local/Python/bin/python.exe
"""

import argparse
import datetime as dt
import glob
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
ROLES_DIR = os.path.join(REPO, "areas", "career", "roles")
DRAFTS_DIR = os.path.join(REPO, "areas", "career", "drafts")
PROFILE = os.path.join(REPO, "areas", "career", "profile.yml")
sys.path.insert(0, HERE)
import cv_route  # noqa: E402  (same directory; the variant table + frontmatter parser)
import track_gate  # noqa: E402  (S&T-only insight rule, 2026-10-11)
import seat_gate   # noqa: E402  (NY-only seat + insight pay exemption, 2026-10-16)

LIVE = ("open", "unverified")
KEEP_FIELDS = ("review", "reviewed_on", "submitted", "submitted_on")
NOTES_HEAD = "## Kenneth's review notes"
NOTES_END = "## Attach this resume"
PACKET_HEADS = ("## Packet", "### Cover letter", "### Statement of interest", "### Resume bullets",
                "### Short answers", "### Short-answer bank", "### The essay", "### The proposal")


def read(p):
    with io.open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read().replace("\r\n", "\n")


def write(p, s):
    with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(s)


def profile_answers():
    """The form answers every portal asks. Values marked ASK_KENNETH / kenneth_only are
    passed through as-is so the draft says who owns them, never guessed."""
    txt = read(PROFILE)

    def get(block, key):
        m = re.search(r"^%s:\n((?:[ \t]+.*\n)+)" % block, txt, re.M)
        if not m:
            return ""
        km = re.search(r"^\s+%s:\s*(.+?)\s*(#.*)?$" % key, m.group(1), re.M)
        return km.group(1).strip().strip('"') if km else ""

    return [
        ("Name", "%s %s" % (get("identity", "first_name"), get("identity", "last_name"))),
        ("Email", get("identity", "email")),
        ("Phone", get("identity", "phone")),
        ("Location", "%s, %s" % (get("identity", "location_city"), get("identity", "location_state"))),
        ("LinkedIn", get("identity", "linkedin")),
        ("Website", get("identity", "website")),
        ("School / degree", "%s - %s, %s (GPA %s/%s, expected %s %s)" % (
            get("education", "school"), get("education", "degree_full"), get("education", "major"),
            get("education", "gpa"), get("education", "gpa_scale"),
            get("education", "expected_graduation_month"), get("education", "expected_graduation_year"))),
        ("Authorized to work in the US", "Yes" if get("eligibility", "legally_authorized_to_work_us") == "true" else "ASK_KENNETH"),
        ("Requires sponsorship (now / future)", "No / No" if get("eligibility", "requires_sponsorship_future") == "false" else "ASK_KENNETH"),
        ("Hours available per week", get("preferences", "hours_per_week_available")),
        ("Transcript", get("documents", "academic_transcript")),
    ]


def packet_section(txt):
    """The packet body: from the first packet-shaped heading to the '## Log' heading."""
    m = re.match(r"---\n.*?\n---\n", txt, re.S)
    body = txt[m.end():] if m else txt
    start = None
    for h in PACKET_HEADS:
        i = body.find("\n" + h)
        if i != -1 and (start is None or i < start):
            start = i
    if start is None:
        return ""
    rest = body[start + 1:]
    end = re.search(r"^## Log\b", rest, re.M)
    return rest[:end.start()].rstrip() if end else rest.rstrip()


def days_left(closes):
    try:
        d = dt.date.fromisoformat(closes)
        return str((d - dt.date.today()).days)
    except Exception:
        return closes or "none stated"


def existing_state(path):
    state = {k: "" for k in KEEP_FIELDS}
    state["review"] = "pending"
    notes = "_(write here - this section is yours and survives every regeneration)_"
    if not os.path.exists(path):
        return state, notes
    old = read(path)
    fm = cv_route.frontmatter(old)
    for k in KEEP_FIELDS:
        if fm.get(k):
            state[k] = fm[k]
    m = re.search(r"^%s\n(.*?)^%s" % (re.escape(NOTES_HEAD), re.escape(NOTES_END)), old, re.S | re.M)
    if m and m.group(1).strip():
        notes = m.group(1).strip()
    return state, notes


def render(fm, packet, state, notes, cv_name, cv_path, answers, role_rel):
    lines = ["---"]
    lines.append('employer: "%s"' % fm.get("employer", ""))
    lines.append('role: "%s"' % fm.get("role", ""))
    lines.append("lane: %s" % fm.get("lane", ""))
    lines.append("role_status: %s" % fm.get("status", ""))
    lines.append("eligible: %s" % fm.get("eligible", ""))
    lines.append("score: %s" % fm.get("score", ""))
    lines.append("closes: %s" % (fm.get("closes", "") or '""'))
    lines.append("days_left: %s" % days_left(fm.get("closes", "")))
    lines.append("apply_url: %s" % fm.get("apply_url", ""))
    lines.append('cv_variant: "%s"' % cv_name)
    lines.append('cv_file: "%s"' % cv_path)
    lines.append("source_role_file: %s" % role_rel)
    lines.append("generated: %s" % dt.date.today().isoformat())
    lines.append("review: %s" % state["review"])
    lines.append("reviewed_on: %s" % (state["reviewed_on"] or '""'))
    lines.append("submitted: %s" % (state["submitted"] or '""'))
    lines.append("submitted_on: %s" % (state["submitted_on"] or '""'))
    lines.append("---")
    lines.append("")
    lines.append("# %s - %s" % (fm.get("employer", ""), fm.get("role", "")))
    lines.append("")
    lines.append("**Review status: `%s`.** Set `review:` to `approved` / `changes` and `submitted:` to `yes` "
                 "with the date once you have clicked submit yourself. Text edits belong in the role file "
                 "(`%s`) - this draft is regenerated from it." % (state["review"], role_rel))
    if fm.get("eligible", "") == "no":
        lines.append("")
        lines.append("> **Eligibility: the posting says NO** - `%s`. This is on the override lane by your "
                     "2026-09-03 call; the board records the posting's words, not an argument." % fm.get("class_years", ""))
    lines.append("")
    lines.append(NOTES_HEAD)
    lines.append("")
    lines.append(notes)
    lines.append("")
    lines.append(NOTES_END)
    lines.append("")
    lines.append("- **%s** - `%s`" % (cv_name, cv_path))
    lines.append("- Routed by `bin/career/cv_route.py` from `areas/career/profile.yml`; %s"
                 % ("exists on disk." if os.path.exists(cv_path) else "**MISSING ON DISK - regenerate with bin/resume/fit.py.**"))
    lines.append("")
    lines.append("## Form answers (from profile.yml)")
    lines.append("")
    lines.append("| Field | Answer |")
    lines.append("|---|---|")
    for k, v in answers:
        lines.append("| %s | %s |" % (k, v))
    lines.append("")
    lines.append("`ASK_KENNETH` / `kenneth_only` = only you answer it. Never guessed onto a form.")
    lines.append("")
    lines.append("## Packet (verbatim from the role file)")
    lines.append("")
    lines.append(packet)
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    directory, table = cv_route.load_table()
    answers = profile_answers()
    os.makedirs(DRAFTS_DIR, exist_ok=True)
    rows, no_packet, written, unchanged = [], [], 0, 0

    for p in sorted(glob.glob(os.path.join(ROLES_DIR, "*.md"))):
        txt = read(p)
        fm = cv_route.frontmatter(txt)
        if not fm or fm.get("status") not in LIVE:
            continue
        slug = os.path.splitext(os.path.basename(p))[0]
        # S&T-only insight rule (2026-10-11): a blocked insight program never reaches the
        # review folder, whatever its status or score says. See track_gate.py.
        if track_gate.blocked(dict(fm, _slug=slug)):
            continue
        if seat_gate.blocked(dict(fm, _slug=slug)):     # NY-only seat rule, 2026-10-16
            continue
        packet = packet_section(txt)
        # A `## Packet` HEADING IS NOT A PACKET, and keying off the heading inflated this
        # index for weeks. On 2026-09-22 two live role files carried a `## Packet` section
        # whose entire body was a paragraph explaining why no packet had been written --
        # cursor-ambassadors ("None this pass, and the reason is above") at score 77, and
        # richmond-fed ("None. It scores below the packet bar at 69"). Both were exported as
        # finished review drafts and both were counted in "35 live roles have a packet".
        # Cursor sat that way for fifteen days at a score ABOVE the >=70 packet gate.
        #
        # The frontmatter `packet:` field is the authoritative answer -- ROLE-SPEC defines it
        # as `none | drafted` and hunter sets it deliberately. Trust the field, not the
        # heading. The heading scan still runs, because it is what EXTRACTS the body; this
        # only decides whether the body counts.
        if str(fm.get("packet", "")).strip() != "drafted" or not packet:
            no_packet.append((slug, fm))
            continue
        cv_name = fm.get("cv_variant") or cv_route.expected(fm, table)[0]
        cv_path = os.path.join(directory, "Lionel, Kenneth Resume - %s.pdf" % cv_name)
        out = os.path.join(DRAFTS_DIR, slug + ".md")
        state, notes = existing_state(out)
        role_rel = "areas/career/roles/%s.md" % slug
        doc = render(fm, packet, state, notes, cv_name, cv_path, answers, role_rel)
        if os.path.exists(out) and read(out) == doc:
            unchanged += 1
        else:
            if not a.dry_run:
                write(out, doc)
            written += 1
        rows.append((fm, slug, state, cv_name))

    live_slugs = {r[1] for r in rows}
    retired = []
    for d in glob.glob(os.path.join(DRAFTS_DIR, "*.md")):
        slug = os.path.splitext(os.path.basename(d))[0]
        if slug == "README" or slug in live_slugs:
            continue
        retired.append(slug)

    def sort_key(r):
        fm = r[0]
        c = fm.get("closes", "")
        return (0 if re.match(r"\d{4}-\d{2}-\d{2}", c) else 1, c, -int(fm.get("score") or 0))

    rows.sort(key=sort_key)
    today = dt.date.today().isoformat()
    idx = ["# Application drafts - review index", "",
           "Generated %s by `bin/career/drafts.py` (Class C, runs in the daily career sweep). "
           "One file per live role with a packet. **You submit; nothing here submits.**" % today,
           "", "Set `review:` and `submitted:` in the draft's frontmatter; those fields and your notes section "
           "survive regeneration. Text changes go in the role file, then rerun.", "",
           "| Closes | Days | Employer - role | Elig. | Score | Resume | Review | Submitted | Draft |",
           "|---|---|---|---|---|---|---|---|---|"]
    for fm, slug, state, cv_name in rows:
        idx.append("| %s | %s | %s - %s | %s | %s | %s | %s | %s | [%s](%s.md) |" % (
            fm.get("closes", "") or "none", days_left(fm.get("closes", "")),
            fm.get("employer", "").replace("|", "/"), fm.get("role", "")[:60].replace("|", "/"), fm.get("eligible", ""), fm.get("score", ""),
            cv_name, state["review"], state["submitted"] or "no", slug, slug))
    # Split the no-packet list by the ROLE-SPEC packet gate (>=70) instead of calling all of
    # it a debt. The old wording said "hunter owes these" about roles scoring 65, 28 and 0 --
    # roles the spec says must NOT have packets. A generated index that reports deliberate,
    # correct decisions as outstanding work manufactures work, and it buries the one line that
    # is a real debt underneath three that are not.
    def _score(fm):
        try:
            return int(str(fm.get("score", "")).strip() or -1)
        except ValueError:
            return -1

    def _row(slug, fm):
        return "- %s - %s (score %s, eligible %s, closes %s) - `areas/career/roles/%s.md`" % (
            fm.get("employer", ""), fm.get("role", "")[:60], fm.get("score", ""),
            fm.get("eligible", ""), fm.get("closes", "") or "none", slug)

    owed = sorted([x for x in no_packet if _score(x[1]) >= 70], key=lambda x: -_score(x[1]))
    below = sorted([x for x in no_packet if _score(x[1]) < 70], key=lambda x: -_score(x[1]))
    if owed:
        idx += ["", "## Live roles scoring >=70 with NO packet (hunter owes these)", ""]
        idx += [_row(s, f) for s, f in owed]
    if below:
        idx += ["", "## Live roles with no packet BY DESIGN (score <70 -- ROLE-SPEC gates packets at 70)", "",
                "These are not a debt. They are tracked, deadline-monitored, and deliberately un-packeted.", ""]
        idx += [_row(s, f) for s, f in below]
    if retired:
        # NOT only "role closed". This bucket is "a draft file exists that this run did not
        # regenerate", which also covers a role that is still OPEN but whose packet was
        # withdrawn -- e.g. richmond-fed on 2026-09-22, whose `## Packet` section turned out
        # to be a refusal note and which correctly stopped producing a draft. Naming the
        # bucket after only one of its two causes made the other look like a bug.
        idx += ["", "## Retired drafts (this run produced no draft: role closed, OR its packet was withdrawn)", ""]
        idx += ["- [%s](%s.md)" % (s, s) for s in sorted(retired)]
    idx.append("")
    if not a.dry_run:
        write(os.path.join(DRAFTS_DIR, "README.md"), "\n".join(idx))

    print("DRAFTS  %s  live_with_packet=%d written=%d unchanged=%d no_packet=%d retired=%d%s" % (
        today, len(rows), written, unchanged, len(no_packet), len(retired), "  (dry run)" if a.dry_run else ""))
    print("review: pending=%d approved=%d changes=%d | submitted=%d" % (
        sum(1 for r in rows if r[2]["review"] == "pending"),
        sum(1 for r in rows if r[2]["review"] == "approved"),
        sum(1 for r in rows if r[2]["review"] == "changes"),
        sum(1 for r in rows if (r[2]["submitted"] or "").lower() in ("yes", "true"))))
    print("index: areas/career/drafts/README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
