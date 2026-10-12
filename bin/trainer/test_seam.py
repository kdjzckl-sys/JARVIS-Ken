#!/usr/bin/env python3
"""Tests for the /dial -> trainer seam. Class C, no network, no fixtures on disk.

WHAT THESE PROTECT
------------------
The seam between the speed dialer and the trainer is a STRING FORMAT. lib/deals.ts
writes it and bin/trainer/mine.py reads it, in two different languages, with no
shared schema between them. That is exactly the kind of join that breaks silently:
change the note format in the dialer and the trainer keeps running, keeps
reporting, and quietly stops seeing real calls -- the same failure that left the
console-logged share at 1 row for three months while calls were being made.

So the format is pinned here. If someone edits the `[disp] t=HH:MM gk=key` line in
lib/deals.ts, these fail loudly instead of the trainer going blind.

  python bin/trainer/test_seam.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import CONNECTED, scrub, scrub_is_clean, scrub_strict  # noqa: E402
from mine import parse_logged  # noqa: E402

FAILS = []


def check(name, got, want):
    if got != want:
        FAILS.append(f"{name}\n      got:  {got!r}\n      want: {want!r}")


def case(name, cond, why=""):
    if not cond:
        FAILS.append(f"{name}{(' -- ' + why) if why else ''}")


# =============================================================================
# The exact strings lib/deals.ts logCall() produces. Keep these VERBATIM --
# paraphrasing them defeats the point of the test.
# =============================================================================
check(
    "gatekeeper with the gk= axis",
    parse_logged("[gatekeeper] t=14:32 gk=deflect-email Gatekeeper — front desk said email it · via /dial"),
    ("gatekeeper", 14, "deflect-email", "front desk said email it"),
)
check(
    "gatekeeper WITHOUT gk= (he skipped it) still parses",
    parse_logged("[gatekeeper] t=09:05 Gatekeeper — took a message · via /dial"),
    ("gatekeeper", 9, None, "took a message"),
)
check(
    "a non-gatekeeper disposition never carries gk=",
    parse_logged("[meeting] t=11:20 Meeting booked — Tues 10am, 20 min · via /dial"),
    ("meeting", 11, None, "Tues 10am, 20 min"),
)
check(
    "duration suffix survives (the route appends it to the note)",
    parse_logged("[conversation] t=16:45 Conversation — talked to the owner (212s) · via /dial"),
    ("conversation", 16, None, "talked to the owner (212s)"),
)
check(
    "an empty note leaves only the label, which is stripped to nothing",
    parse_logged("[no-answer] t=21:00 No answer · via /dial"),
    ("no-answer", 21, None, "No answer"),
)
check(
    "a legacy row written before t= was added still parses",
    parse_logged("[voicemail] Left voicemail — rang out · via /dial"),
    ("voicemail", None, None, "rang out"),
)

# An unknown disposition must be REFUSED, not coerced. Silently mapping it to a
# neighbour would put a fabricated outcome into the ground truth.
check(
    "an unknown disposition key is refused",
    parse_logged("[teleported] t=10:00 Teleported — ??? · via /dial")[0],
    None,
)
check(
    "a prose note that merely looks like a logged row is refused",
    parse_logged("spoke to the gatekeeper, left a voicemail")[0],
    None,
)

# =============================================================================
# The label-stripping rule. Without it the disposition's own display label
# ("Gatekeeper") trips the objection patterns and every gatekeeper call reports
# an objection it never heard.
# =============================================================================
_, _, _, body = parse_logged(
    "[gatekeeper] t=13:00 gk=message-taken Gatekeeper — he's out today · via /dial")
case("the display label is stripped from the body", "Gatekeeper" not in body,
     f"body still contains the label: {body!r}")

# =============================================================================
# The scrub boundary. Anything mined out of a real call can carry identity, and
# these strings are what ride into a persona prompt.
# =============================================================================
s = scrub("Spoke to Maria gk, email them: justin@theagencyre.com or call 201-555-0199")
case("scrub removes the email", "@" not in s, s)
case("scrub removes the phone", "555-0199" not in s, s)
case("scrub removes the first name after the verb", "Maria" not in s, s)
case("scrub_is_clean agrees with scrub", scrub_is_clean(s), s)
case("scrub_is_clean catches what scrub would have removed",
     not scrub_is_clean("reach him at a@b.com"))

# The capitalized form is the one that actually appears in the notes, and an
# early version matched only the lowercase one -- so real gatekeeper first names
# survived into the objection library, which is prompt-bound. Pin both cases.
case("scrub strips a CAPITALIZED 'Spoke to <Name>'",
     "Maria" not in scrub("Spoke to Maria gk, passing it along"))
case("scrub strips a lowercase 'spoke to <Name>'",
     "Maria" not in scrub("spoke to Maria gk, passing it along"))
case("scrub strips the '<Name> gk' shorthand",
     "Kathy" not in scrub("Kathy gk, busy week with closings"))
case("scrub survives a contraction that hides the verb",
     "Maria" not in scrub("Nick Gk, Maria wasn't there yet"),
     r"\bwas\b does not match \"wasn't\" -- this leaked a real name")

# Strict mode is what the objection library and personas use, because those
# strings are pasted verbatim into a prompt that leaves the machine.
strict = scrub_strict("Spoke to Rosele gk, passing info to Keith at Coccia Realty")
case("strict mode drops an unknown capitalized token", "Keith" not in strict, strict)
case("strict mode drops the company too", "Coccia" not in strict, strict)
case("strict mode keeps a weekday", "Tuesday" in scrub_strict("Call back Tuesday"))
case("strict mode keeps ordinary sentence openers",
     "[name]" not in scrub_strict("Not interested, hung up"),
     scrub_strict("Not interested, hung up"))

# =============================================================================
# The connect definition. This deliberately DISAGREES with lib/dialer.ts, which
# marks gatekeeper connected:false. If someone ever "fixes" that divergence by
# editing this set, the trainer loses 55% of its subject matter -- so pin it.
# =============================================================================
# A first name typed in lowercase carries no capital for any pattern to key on.
# Found 2026-10-12 sitting in objections.json real_examples (egress-bound).
case("lowercase name after 'reach' is scrubbed",
     "lenin" not in scrub_strict("best way to reach lenin would be email"))
case("lowercase name after 'left info for' is scrubbed",
     "ted" not in scrub("left info for ted").split())
case("'reach the owner' survives the lowercase-name pass",
     scrub("best way to reach the owner is email") == "best way to reach the owner is email")
case("'asked for the gatekeeper' survives the lowercase-name pass",
     scrub("asked for the gatekeeper") == "asked for the gatekeeper")

case("gatekeeper counts as a connect FOR THE TRAINER", "gatekeeper" in CONNECTED,
     "the trainer's largest subject would vanish from its own dataset")
case("voicemail is not a connect", "voicemail" not in CONNECTED)
case("no-answer is not a connect", "no-answer" not in CONNECTED)


if FAILS:
    print(f"\n  {len(FAILS)} FAILED\n")
    for f in FAILS:
        # ASCII only: this repo's console is cp1252 and a check mark raises
        # UnicodeEncodeError, turning a test failure into a crash report.
        print(f"  [X] {f}")
    print()
    raise SystemExit(1)
print("\n  seam OK — the /dial note format and the scrub boundary both hold.\n")
