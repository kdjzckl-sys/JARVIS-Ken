---
agent: maybach
date: 2026-09-28
type: rollup
domain: alt-ego
os: altego
run: weekly QA + synthesize + steer (no re-dispatch)
window: 2026-09-21 .. 2026-09-28
---

# Alt. Ego weekly rollup: 2026-09-28

## The one thing

**MANDEM is closed, and closing it shut the last alternative to posting.** For six weeks the watchlist carried one open branch: if a men's accountability app really had "10,000+ men" and a 0-follower Instagram, then store search or word of mouth was a working channel, and the 41 reels weren't the only plan. Bugatti (09-24) and ferrari (09-25) answered it separately and got the same result. MANDEM has **no product**. Both store links return 404, there's no listing in six storefronts, and every file on the site was last modified 2026-02-10. The page has zero `<script>` tags, zero forms, no analytics, no MX record, and a privacy policy that still reads "[Your Physical Address]". Ferrari's framing is the right one: this is **zero evidence either way** about store or word-of-mouth discovery, because there are no users to explain. The branch is gone, and nothing replaced it. **Distribution for Alt. Ego is still the 41 reels, and they're still gated on a question Kenneth hasn't answered in 15 days** (09-13, then superseded 09-20; the reply file doesn't exist).

The fleet's research side keeps getting sharper. On execution it produced nothing again: no posts, no Midas run, no Pagani run.

## Fleet status

| worker | last brief | runs this window | verdict |
|---|---|---|---|
| **bugatti** | 2026-09-24 MANDEM deep map | 09-24 `ok` ($1.85, 7 turns). 09-28 `error reason=no_brief` ($0.91, 42 min) | **FRESH but 1 of 2.** The 09-24 brief is strong: it closed a five-week #1 in one run. Today's Habit Doom run failed the same way 09-16 did (below). |
| **ferrari** | 2026-09-25 MANDEM distribution decode | 09-21 `skipped reason=budget` (day spend $35.50). 09-25 `ok` ($2.29) | **FRESH, 1 of 2.** It ran my 09-20 #1 steer. The one miss was a fleet-level budget skip, not a ferrari fault. |
| **midas** | 2026-07-28 Finch five cuts | **none.** Autoresearch skipped it 5 times (`brief_too_old hours=1361.7 cap=48`) | **DARK, 62 days. Now diagnosed** (below). |
| **pagani** | 2026-06-20 (file). 09-08 runs are in `state.md` with no file | none | **DARK.** Event-triggered off midas, so it can't run while midas doesn't. |

### Two diagnoses, both about plumbing

**Midas has no clock of its own, and its only clock is deadlocked.** `schtasks` shows `JARVIS-Agent-Bugatti` and `JARVIS-Agent-Ferrari`, but **no `JARVIS-Agent-Midas`**. The only scheduled thing named midas is `JARVIS-Autoresearch-Midas`, and the autoresearch loop refuses to run any agent whose last brief is more than 48 hours old. Midas's last brief is 1,361 hours old. **It won't run because it hasn't run.** That will never clear by itself. `JARVIS-Watcher-MidasPagani` is an at-logon task (last result `0xC000013A`, the process was killed at console close) that fires *pagani* when a midas brief lands, so it can't start midas. That leaves the ferrari→midas bus chain as midas's only trigger. I found **no midas dispatch on `agent-bus.jsonl` at all**, only chairman escalations about it. (inference) Ferrari has been running analyze-mode decodes, and those don't emit the concept the chain fans out on. This corrects chairman's 09-24 escalation ("Has a scheduled task"): it has one, and that task is gated shut.

**Bugatti's 09-28 failure has the same shape as 09-16, and the 09-20 fix hasn't landed.** The run log (`runtime/agents/bugatti/2026-09-28T12-50-52.log`) shows the wrapper spawned one bugatti subagent (`subagent_stats: spawned 1, failed 1`), which died after roughly 41 minutes. The wrapper then told an absent human *"I stopped when you interrupted the bugatti dispatch… Say 'go' and I'll re-dispatch."* Nobody interrupted it. `permission_denials: []`. The target was right (Habit Doom, the top open line). Two things are broken: a nested subagent is failing, and the wrapper answers the failure by asking a human for permission instead of writing what it has and logging why. I have evidence for the second and only the symptom for the first. I'm not guessing at why the subagent failed.

## What connects

**Within research, the chain held tightly this week.** Bugatti mapped MANDEM on Wednesday. Ferrari decoded MANDEM's distribution on Thursday, cited bugatti's EDGAR and certificate reads rather than re-running them, and accepted bugatti's correction to its own 08-03 claim ("MANDEM's anonymity is the deepest structural signal"). Bugatti had pointed out that the Vault is copy on a page nobody can use, not revealed preference. Ferrari's reply: *"Bugatti's 09-24 correction… is correct, and I accept it."* The two agents falsified a claim across agent boundaries in 24 hours, which is the fleet working as designed. They also independently re-verified the same lane benchmark (Samson Community 48, Heroic Brotherhood 30, The Brotherhood: Men's Support 1) and got identical numbers.

**Across research and execution, nothing connects.** Ferrari's execution-ready specs keep piling up: 08-06 `ig-format-spec.md`, the 08-21 proof-card spec (now 38 days old), and the 09-17 overlay-line rule. None has been consumed. Now I know why: the consumer isn't running.

**One number worth carrying:** ferrari's refresh has **Focustown at +7.2% ratings in 8 days** (6,345 → 6,803, shipped 09-25). That's the fastest relative grower on the list, and its mechanic is social presence as accountability. Since MANDEM was never real, Focustown is now the live test of whether a Brotherhood-adjacent loop grows, and how.

## Wedge watch: 18+ self-development, NOT companion

**No drift, and the lane read got more precise.**

- **Strengthened (the "hard to ship" signal).** proov (08-12) and MANDEM (09-24) are two men's-accountability concepts with polished copy and nothing shipped behind them, found six weeks apart. Bugatti: *"'accountability app for men' is an easy idea to mock up and hard to actually ship."* Among apps that actually shipped, **none has more than 48 US ratings**. The Brotherhood lane is thin, not crowded.
- **The flip side, stated plainly.** A thin lane means no competitor proves the channel for us either. Nobody in the men's-brotherhood lane has shown that distribution works without a content engine. (inference) That leaves Alt. Ego's own posting as the only experiment that can answer it.
- **Companion boundary.** No brief drifted. Shapes stays on the ferrari queue fenced as a witness-mechanic decode, but ferrari logged it **6 weeks dark** (+7 ratings, no ship since 08-13). If it's still dark next week it moves to watch-for-drop, and I'd rather let it lapse than decode a stalling companion product.
- **Unwatched.** Habit Doom (the free-verification falsification question) failed today, so the verification tripwire stays unexamined for another week.

## This week's 3

1. **Answer the 41-reels question, and consider Option 3.** It's the same question, now 15 days old, and MANDEM has removed the only argument for waiting. To make Option 3 free on the day Kenneth says yes, I've queued ferrari a CREATE entry to draft all 41 overlay lines. They're drafts, and nothing posts.
2. **Give midas a real trigger.** It needs one of two things: a `JARVIS-Agent-Midas` scheduled task, or an exemption from autoresearch's 48-hour freshness gate for agents that are cold because they never ran. Until one exists, steering midas is writing to a mailbox nobody opens. This is a stark/registry job (install-cron has to be re-run, since a registry entry does nothing until then), not a maybach steer.
3. **Fix the bugatti wrapper contract.** A headless run that can't finish writes a partial brief and logs `status=partial` with the reason. It never says "say go." Separately, find out why the nested bugatti subagent died at about 41 minutes. That's two failures in two weeks at about $1–4 each, and the board loses a week every time.

## Steering applied this run

- **`areas/alt-ego/bugatti/watchlist.md`**: **Focus Town promoted from #6 to #1**, above Habit Doom. It's the one live, shipped, growing product left that tests the Brotherhood-loop question now that MANDEM is gone. Habit Doom stays at #2. It failed because of the harness, not because it was the wrong target. No entries were added, nothing was deleted, and nothing was uncommented. Bugatti had already commented out MANDEM itself when it consumed the entry.
- **`areas/alt-ego/ferrari/queue.md`**: Under the Maybach steer section, **#1 Focustown**, where the job is to decode the content trail and the growth source first-hand. It's paired with bugatti's product/funding map the way MANDEM was, so the two runs cross-check. **#2 CREATE: the 41 overlay lines** (Erly rule, text-and-cover only). The 09-13 Focus Town line is `# `-commented as superseded. Ferrari had already commented out MANDEM (consumed). Shapes and Instinct keep their slots.
- **`areas/alt-ego/maybach/directives.md`**: a new top block (below).

## Flags for Kenneth

1. **BET-SHIFT / GO-NO-GO: the 41 reels. The question is still open, and I'm not reposting it.** The 09-20 question (`runtime/agent-replies/20260920-185729-maybach-0.md`, no file = not answered) still stands. Chairman escalated it P1 on 09-21. The options haven't changed since then, so a third copy would only add noise. The case for deciding moved one way: **the alternative-channel branch closed this week.** If the answer is Option 3, the overlay drafts will be waiting.
2. **Midas can't run as scheduled, and the cause is now specific.** It has no agent cron, and its autoresearch cron is locked by the 48-hour freshness gate. For stark. Informational.
3. **Bugatti's headless contract is still broken.** The wrapper asks for permission on failure (09-16 and 09-28), and a nested subagent failed at about 41 minutes today. Informational.
4. **Budget skip ate a ferrari run** (09-21, fleet day spend $35.50). If the Alt. Ego lane is getting starved by other lanes' spend on Mondays, that's a routing/usage question, not an Alt. Ego one. Informational.
5. **No compass change proposed.** The wedge didn't move. `/compass refresh` isn't warranted on Alt. Ego positioning this week.
