# FRIDAY: pitch (Pitch Council, 2026-11-04)

Venture id `friday`. Stage `prototype`, owner forge. Part of Kenneth's all-ideas run: **judged as a pre-revenue idea.** Revenue to date is $0 and there are no outside users. The build counts as a prototype, not traction (os/forge/2026-11-04-all-ideas-council.md).

**Problem.** "The expensive part of a meeting is not the meeting — it is that the other seven contexts keep running in his head while he is in it, and that the meeting itself evaporates the moment it ends." (jarvis-friday/README.md)

**Who has it.** People who run back-to-back calls across several roles. Kenneth built it for himself, but no real-meeting use is on record (see "Why him"). Which outside segment would pay: UNKNOWN.

**What they do today.** UNKNOWN. The README names Cluely as "the same idea".

**The product.** A heads-up overlay that listens to both sides of a call and answers on a keypress. It is hidden from whatever you screen-share. A warm lane answers in about 1.5 s; a deep lane (22-67 s) can reach the calendar, notes and other connectors. On a keypress it writes the transcript and a recap of what was decided to an inbox. 239 offline selftest checks are green, and it captures live on both channels. Ultron gated the third-party fast lane (10-14) and passed the warm lane with conditions (10-15). (jarvis-friday/README.md)

**Why now.** UNKNOWN

**How it makes money.** UNKNOWN. No price has been named.

**Why him.** He built it. There is no record of it being used in a real meeting: decisions/2026-09-01-voice-lane-egress-and-guard-reach.md (line 146) records that it had never been run, and an open P0 in inbox.md (line 207) says not to run it in a real meeting until the fast lane's egress is fixed. Its edge over a standalone copilot, per the README, is that it reaches his whole connector fleet. Whether that edge survives outside his own setup is UNKNOWN.

*Chair's correction, 2026-11-04, before round 1:* an earlier draft said he "runs it on his own calls". The clerk's fact pack found no evidence of that, so it was removed.

**The ask.** Should Kenneth turn FRIDAY from a personal tool into a product for other people? Hours per week: UNKNOWN.

**Prototype.** The local build at `jarvis-friday/` (README, source, selftests). It isn't deployed; seats read it and run nothing.
