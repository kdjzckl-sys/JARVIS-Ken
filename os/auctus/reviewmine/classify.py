"""Sort a 1-2 star review into the operations leaks Auctus fixes. Class C: regex only, no model, $0.

The method (Kenneth, 2026-11-17): most angry reviews aren't about the work. They're about four things:
nobody called back, nobody showed up on time, the quote changed, nobody explained the situation.
Each of those is a process leak, and each has a fix Auctus sells. `quality` and `attitude` are kept
separate so they never inflate the four that matter; `quality` is the one leak Auctus can't fix.

classify(text) -> {"buckets": [...], "hits": {bucket: [matched phrase, ...]}}
"""
from __future__ import annotations

import re

B = chr(92)  # backslash built at runtime: shell patching has collapsed literal escapes before


ESC = {"~b": B + "b", "~s": B + "s", "~w": B + "w", "~d": B + "d", "~.": B + ".", "~$": B + "$"}


def _rx(*parts: str) -> re.Pattern:
    s = "|".join(parts)
    for k, v in ESC.items():
        s = s.replace(k, v)
    return re.compile(s, re.I)


LEAKS = {
    # 1. Nobody called back: the missed call, the unanswered inquiry, the voicemail black hole.
    "callback": _rx(
        r"never (called|call|got|get|heard|hear)~b[^.!?]{0,20}(back|return|response|reply)",
        r"(no|zero|never a) (call|phone call|response|reply|callback|call back|follow[- ]?up)~b",
        r"(didn'?t|did not|don'?t|do not|won'?t|wouldn'?t|never) (call|get back|respond|reply|answer|pick up|return)",
        r"(unreturned|not returned|never returned) (call|calls|message|messages|email)",
        r"left (a |several |multiple |\d+ )?(message|messages|voicemail|voicemails|vm)",
        r"(voicemail|voice mail) (is )?(full|box)",
        r"(can'?t|couldn'?t|could not|cannot|unable to) (get ahold|get a hold|reach|get through|get anyone|get someone)",
        r"no one (answers|answered|picks up|picked up|called|responded|got back)",
        r"(nobody|noone) (answers|answered|picks up|picked up|called|responded|got back)",
        r"ghost(ed|ing)~b", r"~bcall(ed)? (them )?(back )?(\d+|several|multiple|many|countless|numerous) times",
        r"still waiting (for|on) (a |the )?(call|response|reply|callback|quote|estimate)",
        r"never (heard|got) (anything|a word)",
    ),
    # 2. Nobody showed up on time: no-shows, blown windows, day-of cancellations, waiting all day.
    "punctuality": _rx(
        r"no[- ]show", r"never (showed|show|came|come|arrived|turned up)",
        r"no (one|body|tech|techs|technician|plumber|electrician|worker|workers|crew|contractor) (ever )?(showed|came|arrived|turned up)",
        r"(didn'?t|did not|failed to) (show|come|arrive|turn up|make it)",
        r"(hours?|hrs?|\d+ minutes|an hour|two hours|3 hours) late", r"~blate~b[^.!?]{0,25}(again|every|each|without)",
        r"waited (all day|all morning|all afternoon|for hours|\d+ hours|hours|around)",
        r"(stood|stand) (me |us )?up", r"(missed|blew|skipped) (the |my |our )?(appointment|window|time slot)",
        r"(cancel+ed|rescheduled|resched) (on me |on us )?(the )?(day of|last minute|same day|morning of|\d+ times|again|twice)",
        r"(last[- ]minute|same[- ]day) (cancel|reschedul)", r"(arrival|appointment|service) window",
        r"took (the )?(day|time) off (work )?(and|for)", r"no (eta|e~.t~.a|heads up|notice)~b",
    ),
    # 3. The quote changed: estimate vs invoice, surprise fees, bait and switch.
    "quote": _rx(
        r"(more|higher|double|twice|triple) (than|the) (what )?(was |we were |i was )?(quoted|estimated|the quote|the estimate|originally)",
        r"(price|quote|estimate|bill|cost|invoice|total) (went up|changed|doubled|tripled|increased|jumped|was higher|was double|skyrocketed)",
        r"(hidden|surprise|extra|additional|unexpected|junk|bogus) (fee|fees|charge|charges|cost|costs)",
        r"bait[- ]and[- ]switch", r"up[- ]?charg", r"over[- ]?charg", r"price goug",
        r"charged (me |us )?(for|extra|more|an extra|a fee|twice|double)", r"(never|didn'?t|did not) (give|provide|send) (a |an |us a |me a )?(quote|estimate|price)",
        r"quoted (me |us )?~$?~d", r"(diagnostic|service call|trip|call[- ]out) (fee|charge)",
        r"~bnickel and dim", r"rip[- ]?off", r"ripped (me |us )?off",
    ),
    # 4. Nobody explained: no updates, no communication, left in the dark, no idea what was done.
    "explanation": _rx(
        r"(didn'?t|did not|never|wouldn'?t|refused to|failed to|couldn'?t) (explain|tell (me|us) (what|why|how)|clarify|update|keep (me|us) (informed|updated|posted))",
        r"(no|zero|poor|terrible|horrible|lack of|bad|awful|non[- ]?existent) (explanation|communication|updates?|info|information|transparency)",
        r"(kept|left) (me |us )?in the dark", r"no idea (what|why|how|when)", r"(without|w/o) (any )?(explanation|telling|asking|warning|notice|consent)",
        r"never (told|informed|explained|mentioned|updated)", r"(confus|unclear|misled|mislead)",
        r"(had|have) to (keep )?(chase|chasing|follow up|call (them|him|her))",
        r"(nobody|no one) (told|explained|knew|could tell|could explain)",
    ),
    # Not a leak Auctus fixes, kept so it never inflates the four above.
    "quality": _rx(
        r"(shoddy|sloppy|poor|bad|terrible|horrible|subpar|botched|careless|incompetent|amateur) (work|job|workmanship|repair|install|installation)",
        r"(didn'?t|did not|never) (fix|work|repair|solve)", r"(still|again) (leak|broken|not working|doesn'?t work|clogged)",
        r"(damaged|broke|ruined|destroyed) (my|our|the)", r"had to (hire|call|get) (someone|another|a different)",
        r"(redo|re-do|fix) (their|his|the) (work|mess|mistake)",
    ),
    "attitude": _rx(
        r"~b(rude|disrespectful|condescending|arrogant|dismissive|unprofessional|hung up|yelled|screamed|attitude|nasty|belittl)",
    ),
}

CORE = ("callback", "punctuality", "quote", "explanation")

# What each leak costs and what Auctus builds against it. Plain language: this is said on the call.
FIX = {
    "callback": ("missed calls and slow replies", "missed-call text-back, a 5-minute speed-to-lead rule and an after-hours answering flow"),
    "punctuality": ("no-shows and blown arrival windows", "automatic confirmations, a day-before reminder and an on-my-way text with a live ETA"),
    "quote": ("quotes that change at the invoice", "written quotes the customer approves, and a change-order step before any extra work"),
    "explanation": ("customers left in the dark", "a plain-language job summary sent after each visit and status texts while the job is open"),
}


def classify(text: str) -> dict:
    t = re.sub(r"\s+", " ", (text or "").replace("’", "'"))
    hits: dict[str, list[str]] = {}
    for name, rx in LEAKS.items():
        found = [m.group(0) for m in rx.finditer(t)]
        if found:
            hits[name] = found[:3]
    return {"buckets": [b for b in LEAKS if b in hits], "hits": hits}


def _selftest() -> None:
    cases = {
        "Called 4 times and left two voicemails, nobody ever called me back.": {"callback"},
        "Tech was a no-show twice. I took the day off work for nothing.": {"punctuality"},
        "Quoted $350 on the phone, the bill came to $900. Hidden fees everywhere.": {"quote"},
        "They replaced parts without telling me and never explained what was wrong.": {"explanation"},
        "Showed up 3 hours late, charged more than the estimate and was rude about it.": {"punctuality", "quote", "attitude"},
        "Sloppy work, the sink still leaks. Had to hire someone else.": {"quality"},
        "Great service, fast and friendly.": set(),
    }
    bad = 0
    for text, want in cases.items():
        got = set(classify(text)["buckets"])
        if not want <= got or (not want and got):
            bad += 1
            print("FAIL", sorted(want), "got", sorted(got), "|", text)
    print("selftest:", "ok" if not bad else f"{bad} failed", f"({len(cases)} cases)")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    _selftest()
