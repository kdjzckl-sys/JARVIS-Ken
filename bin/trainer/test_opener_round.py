#!/usr/bin/env python3
"""Tests for the opener round. Class C, no network, no fixtures on disk.

WHAT THESE PROTECT
------------------
opener_round.py ranks ten opening lines. It must (1) take every number from
score.py, never its own arithmetic, (2) flag only what the evidence names (the
Gong bad-time phrase, not every polite question), (3) never score a skipped
pickup as a zero, and (4) ship a card that carries no identity, because the card
is pasted into a roleplay prompt.

  python bin/trainer/test_opener_round.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib import scrub_is_clean  # noqa: E402
from opener_round import load_card, score_round  # noqa: E402
from score import score_opener  # noqa: E402

FAILS = []


def case(name, cond, why=""):
    if not cond:
        FAILS.append(f"{name}{(' -- ' + why) if why else ''}")


CARD = load_card()
BY_ID = {p["id"]: p for p in CARD["pickups"]}


def one(pid, line):
    res = score_round({pid: line}, CARD)
    return res["ranked"][0]


# --- the card ----------------------------------------------------------------
kinds = [p["kind"] for p in CARD["pickups"]]
case("card has ten pickups", len(kinds) == 10)
case("card mix is the tape's mix: 6 gatekeeper / 3 busy-dm / 1 live-dm",
     (kinds.count("gatekeeper"), kinds.count("busy-dm"), kinds.count("live-dm")) == (6, 3, 1))
case("pickups carry no email / phone / url (they are pasted into the roleplay)",
     scrub_is_clean(json.dumps(CARD["pickups"])))
case("creator lines start empty -- never guessed",
     CARD["creator_lines"]["lines"] == [])

# --- the Gong flag: only the phrase Gong tested ------------------------------
r = one("p10", "Hi, this is Kenneth -- did I catch you at a bad time?")
case("'did I catch you at a bad time' is flagged", "bad_time_ask" in r["flags"])
r = one("p10", "Hi, this is Kenneth. Got a minute?")
case("'got a minute' is NOT flagged as the Gong bad-time line", "bad_time_ask" not in r["flags"],
     "the study did not test it; flagging it would put words in Gong's mouth")

# --- the gatekeeper fold vs. the hold ----------------------------------------
fold = one("p02", "No problem, I'll just call back later.")
hold = one("p02", "Hi, it's Kenneth, I'm calling about how your office handles new-lead "
                  "follow-up. Is the broker in this morning?")
case("gatekeeper fold is flagged", "folded" in fold["flags"] and "no_dm_ask" in fold["flags"])
case("gatekeeper hold asks for the DM", "no_dm_ask" not in hold["flags"])
case("the hold outranks the fold", hold["score"] > fold["score"],
     f"hold {hold['score']} vs fold {fold['score']}")

# --- busy decision-maker: a named time or it is not a next step --------------
vague = one("p09", "Sure, I'll call you Monday.")
named = one("p09", "Monday works. Can I put ten minutes on your calendar at 10am?")
case("a time plus a calendar ask clears no_named_time", "no_named_time" not in named["flags"])
case("the named slot outranks the vague callback", named["score"] > vague["score"],
     f"named {named['score']} vs vague {vague['score']}")

# --- pitch before permission ---------------------------------------------------
r = one("p10", "We help title agencies automate their closing paperwork with AI agents.")
case("a pitch-first opener is flagged", "pitched_early" in r["flags"])

# --- the number is score.py's ------------------------------------------------
line = "Hi, it's Kenneth, calling about your closing follow-ups. Is the owner around?"
r = one("p01", line)
case("opener dimension equals score.py's score_opener",
     r["dims"]["opener"]["score"] == round(score_opener([line])[0], 3))

# --- skipped is not zero -----------------------------------------------------
res = score_round({"p01": line}, CARD)
case("unanswered pickups are skipped, not scored", res["n_scored"] == 1 and len(res["skipped"]) == 9)
case("the mean covers answered pickups only", res["mean"] == res["ranked"][0]["score"])


if FAILS:
    print(f"\n  {len(FAILS)} FAILED\n")
    for f in FAILS:
        print(f"  [X] {f}")
    print()
    raise SystemExit(1)
print("\n  opener round OK -- the card, the flags and the ranking all hold.\n")
