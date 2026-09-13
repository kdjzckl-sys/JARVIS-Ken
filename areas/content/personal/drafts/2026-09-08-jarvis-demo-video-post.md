# JARVIS demo video — LinkedIn post copy (2026-09-08)

Companion caption for `bin/demo-video/out/jarvis-demo-1080x1350.mp4`.
Draft only. Nothing scheduled, nothing sent.

This supersedes Post 2 in `2026-09-05-linkedin-three-posts.md` for the video cut —
two numbers in that draft are wrong (see **Corrections** below).

---

## Caption

I run two companies, a 3.9, an internship, and a training block. The expensive part was never switching between them. It was that the ones I wasn't touching kept running as open tabs in my head.

So I built the thing that closes them.

JARVIS is my operating system. 1,451 commits since May. 34 agents. 15 autonomous loops. A voice orchestrator, a cockpit, and a second brain that everything reads from before it answers.

The part I did not expect: almost none of the hard work was intelligence. It was constraints.

Three of the worst bugs I shipped had nothing to do with a model being wrong.

A store that was supposed to collect the ground truth for a learning loop sat at zero bytes for months. Not a discipline problem — a wiring bug. Nothing was ever writing to it, and nothing was checking.

An outreach lane produced 100 drafts and sent zero, across 145 contacts, for weeks. Every individual piece worked. The path from draft to send had never been closed.

A build gate reported green on code that didn't typecheck, because a stale cache file was answering for it.

Every one of those is a system confidently reporting success while doing nothing. That's the actual failure mode of automation, and a better model doesn't fix it. So most of what I've built since is boring on purpose: kill conditions with dates on every decision, an append-only log that supersedes instead of edits, and deterministic checks everywhere a model wasn't earning its cost.

Building this video was the same lesson again. The capture script redacts client data before it films. The first version logged "redacted 0 panels" and filmed the unredacted screen anyway. It now refuses to record until it has verified the data is actually gone.

Autonomy is easy to demo. It's expensive to trust.

---

## Corrections vs. the 09-05 draft

| Claim in 09-05 draft | Correct as of 09-08 | Source |
|---|---|---|
| "the last eight months" | ~4 months — first commit **2026-05-16**, 115 days | `git log --reverse --format=%ad \| head -1` |
| "1,345 commits" | **1,451** | `git rev-list --count HEAD` |
| 34 agents / 15 loops | unchanged, still correct | `.claude/agents/`, `bin/loops/configs/` |

The eight-months claim is the one that matters. It is checkable by anyone who ever sees
the repo, and it inflates the timeline by 2x in the direction that flatters. "Since May"
is both true and a better number — 1,451 commits in 115 days is the more impressive fact.

## Not claimed (deliberately)

- No Auctus client (none signed as of 2026-09-02) — the video redacts the pipeline
  counters and open-ACV figure rather than let them read as revenue.
- No users, no revenue, no outcomes attributed to JARVIS.
- Nothing about what the loops produced — only that they run.

## Posting notes

- Native upload, no link in the post body. 4:5 crop takes maximum feed height.
- Silent — LinkedIn autoplays muted. First 3 seconds are the hook card, so it reads
  with sound off and without tapping.
- The three bugs in the caption are the same three in the film's argument; the
  long-form version is `areas/content/personal/blog/2026-09-05-confident-emptiness.md`
  if you want a first-comment link.
