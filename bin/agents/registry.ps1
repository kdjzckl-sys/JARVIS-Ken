# Agent autonomy registry — single source of truth for which agents run on cron,
# what prompt template they use, and when they fire.
#
# Schedule format is the union of:
#   - DaysOfWeek: array of [Monday..Sunday] (string names — Task Scheduler enum)
#   - At: "HH:MM" 24h, local time (America/New_York — Kenneth's TZ)
#   - Daily: $true if it should run every day (overrides DaysOfWeek)
#
# `MaxInputTokens` is the hard cap per run. `DailyBudgetUsd` is checked at
# runner start against runtime/agent-usage.log (sum of today's "cost_usd"
# fields). Skip if exceeded; log the skip.
#
# Pagani has an entry but NO schedule (2026-10-09): it is event-triggered by a
# Midas brief landing (bin/agents/midas-pagani-watcher.ps1, installed by
# install-watcher.ps1) and runs on demand. See the midas/pagani block below.

# `Autoresearch` field — opts an agent into the windowed/24-7 improvement
# loop and sets its cadence mode:
#   @{ Mode = "window" } → fires across the daily window (WindowStart for
#                          WindowDurationHours), re-firing every RefireEveryMinutes.
#   @{ Mode = "247" }    → fires all day, same re-fire interval.
# Absent = not on autoresearch.
#
# `RandomDelayMinutes` — jitter on the trigger, default 15 (install-cron.ps1).
# Load-bearing: it is what spreads a catch-up dump when the box was powered off,
# which killed 11 tasks on 2026-07-30. Lower it ONLY for a genuinely time-pinned
# run (kenny's market reads are set to 2); raising it is always safe.
# An entry with an Autoresearch field but no Daily/DaysOfWeek (e.g. midas) is
# autoresearch-only — install-cron.ps1 skips its daytime task registration.

$global:JarvisAgentRegistry = @(
    @{
        Agent          = "mercedes"
        TaskName       = "JARVIS-Agent-Mercedes"
        PromptTemplate = "mercedes-weekly.md"
        DaysOfWeek     = @("Monday")
        At             = "07:00"
        MaxInputTokens = 500000
        MaxTurns       = 40   # 30 -> 40 2026-10-28: runs died at max_turns; per-run spend now capped at the remaining daily budget (_runner.ps1)
        Autoresearch   = @{ Mode = "window" }
        Description    = "Auctus research — surfaces AI gaps in the industry of the week."
    },
    @{
        Agent          = "aston"
        TaskName       = "JARVIS-Agent-Aston"
        PromptTemplate = "aston-weekly.md"
        DaysOfWeek     = @("Tuesday", "Friday")
        At             = "08:00"
        MaxInputTokens = 400000
        MaxTurns       = 25
        Autoresearch   = @{ Mode = "window" }
        Description    = "Auctus marketing — drafts ops-buyer LinkedIn/social copy from latest Mercedes brief."
    },
    @{
        Agent          = "bmw"
        TaskName       = "JARVIS-Agent-Bmw"
        PromptTemplate = "bmw-weekly.md"
        DaysOfWeek     = @("Tuesday")
        At             = "06:00"
        MaxInputTokens = 500000
        MaxTurns       = 30   # 20 -> 30 RATIFIED by Kenneth 2026-10-28 (routing/policy.json agent:bmw-nightly). Was capped 2026-06-12 to bound ~$9/run; spend is now bounded by _runner.ps1's per-run cap = remaining $8/day carve-out.
        # $8/day sub-budget carved OUT of the shared $JarvisDailyBudgetUsd pool,
        # added 2026-08-27 alongside the nightly vertical rotation below. It is on
        # THIS entry, not that one, and the placement is load-bearing: _runner.ps1
        # resolves a multi-task agent with `Select-Object -First 1`, so the FIRST
        # bmw entry governs Model, budget and MaxTurns for EVERY bmw fire. A
        # DailyBudgetUsd on the nightly entry would have been advisory and silently
        # never applied - the same trap already documented on Chairman-Digest.
        # $8 is also a tightening, not a loosening: bmw was previously uncapped
        # against the shared pool, which is how the 2026-07-31 run spent $37.38
        # (125% of the entire fleet cap) and locked out dyno for the day. The
        # sub-budget is SHARED across all bmw fires per day.
        DailyBudgetUsd = 8.00
        # PER-RUN dollar ceiling, passed to the CLI as --max-budget-usd (verified
        # present on 2.1.266). DailyBudgetUsd above CANNOT bind bmw: it is a
        # PRE-FLIGHT check, and bmw fires once a day, so it always evaluates at
        # $0 spent, passes, and then the single run is unbounded. That is how a
        # $8/day cap sat over runs of $22.08 (09-07), $21.09 (09-08) and $86.80
        # (max since 08-10) without ever firing. A per-day cap on a once-a-day
        # agent only ever gates the SECOND run, and there is no second run.
        #
        # $30 is a BLOWOUT PREVENTER, not a saving: bmw's median run since 08-10
        # is $24.84, so this bounds the $43-87 tail and leaves the norm alone.
        # The saving is the model pin, not this. bmw carries no Model field and
        # therefore inherits the interactive CLI default (Opus 5 1M) — which is
        # why its runs cost 10-20x the Sonnet-pinned agents (kenny $1.52 median,
        # chairman $1.23, lambo $0.82). That is a Routing Council call (CLAUDE.md
        # §8), not a runner change; this cap is what can be set without one.
        #
        # Placement matches DailyBudgetUsd: First-1 resolution means this entry
        # governs BOTH bmw TaskNames. Do not move it to the nightly entry.
        MaxBudgetUsd   = 30.00
        Autoresearch   = @{ Mode = "window" }
        Description    = "Auctus lead-gen — target list + decision-makers for latest Mercedes industry."
    },
    # -- bmw (SECOND TaskName) - nightly vertical rotation, added 2026-08-27.
    #    Kenneth asked for standing overnight lead-gen across eight financial
    #    verticals plus real estate. One agent cannot hold nine verticals in one
    #    run without either padding or going shallow, so the lane is picked
    #    DETERMINISTICALLY by weekday in bin/loops/nightly-vertical.py (Class C, no
    #    LLM, ~40ms) and the model is handed one lane per night:
    #      Wed accounting | Thu IB+PE | Fri hedge funds+S&T | Sat VC+startups
    #      Sun financial services | Mon real estate (standing priority)
    #    TUESDAY IS DELIBERATELY ABSENT - the weekly Mercedes-driven run above owns
    #    it, so the two bmw fires never land on the same day and never split the $8.
    #
    #    02:40 is chosen clear of every other night task: autoresearch staggers
    #    00:00-00:33, reaper 00:17, dyno-outbound 00:00, boutique-filter 01:15,
    #    goal-runner 02:00, reflect-all 03:30. Keep it clear - the 2026-07-30
    #    catch-up dump fired 25 tasks in three seconds because RandomDelay does not
    #    cover catch-up starts.
    #
    #    Cache safety: bmw's TTL is 240min and this template composes a
    #    byte-identical prompt every night (the lane comes from the script at
    #    RUNTIME, not the template), so the 4h window is the only thing stopping a
    #    replay from serving Wednesday's accounting brief as Thursday's IB brief.
    #    4h cannot span the 24h gap between two nightly fires. Do NOT raise bmw's
    #    CacheTtlMinutes past ~12h without re-reading this.
    #
    #    Model/budget/MaxTurns all come from the entry above (First-1 resolution);
    #    the fields here are advisory and are omitted rather than written as a lie.
    #    bmw is in $JarvisAgentRequiresBrief, so a night that files no brief logs
    #    status=error reason=no_brief instead of a false green.
    @{
        Agent          = "bmw"
        TaskName       = "JARVIS-Agent-Bmw-Nightly"
        PromptTemplate = "bmw-nightly-verticals.md"
        DaysOfWeek     = @("Wednesday", "Thursday", "Friday", "Saturday", "Sunday", "Monday")
        At             = "02:40"
        MaxInputTokens = 500000
        Description    = "Auctus lead-gen - nightly vertical rotation (accounting / IB+PE / hedge funds+S&T / VC+startups / financial services / real estate)."
    },
    @{
        Agent          = "bugatti"
        TaskName       = "JARVIS-Agent-Bugatti"
        PromptTemplate = "bugatti-weekly.md"
        DaysOfWeek     = @("Wednesday", "Saturday")
        At             = "07:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
        Autoresearch   = @{ Mode = "window" }
        Description    = "Alt. Ego research — consumer AI / persona / creator competitor scan."
    },
    @{
        Agent          = "ferrari"
        TaskName       = "JARVIS-Agent-Ferrari"
        PromptTemplate = "ferrari-weekly.md"
        DaysOfWeek     = @("Monday", "Thursday")
        At             = "09:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
        Autoresearch   = @{ Mode = "window" }
        Description    = "Alt. Ego marketing — live-ingest next competitor in queue, decode + draft concepts."
    },
    # ── midas + pagani: the Claude headless lanes. Added 2026-10-09 by ratified
    #    decision (decisions/2026-10-09-midas-pagani-claude-lane.md; routing/
    #    policy.json agent:midas + agent:pagani -> claude-sonnet-5, Class A). Both
    #    left Hermes (Gemini/Mistral), whose runs never wrote this ledger.
    #
    #    NO SCHEDULE, ON PURPOSE. Kenneth makes Alt. Ego reels by hand, so neither
    #    seat runs on a clock. No Daily/DaysOfWeek = install-cron.ps1 registers no
    #    daytime task for either, and none is needed: _runner.ps1 reads this file
    #    at run time. Triggers:
    #      - on demand:  _runner.ps1 -Agent midas   |   _runner.ps1 -Agent pagani
    #      - midas:      JARVIS-Autoresearch-Midas (existing task). It acts only on
    #                    a midas brief < 48h old, so it sharpens; it never originates.
    #      - pagani:     JARVIS-Watcher-MidasPagani (logon task). One pagani run per
    #                    settled burst of new midas briefs.
    #    All three read JARVIS/wiki/raw/agents/midas/, which is where midas writes
    #    on this lane (its agent def + midas-autonomous.md). The bus engine files
    #    under areas/alt-ego/<agent>/<slug>/brief.md instead, which nothing scans.
    #
    #    RunAsAgent = the runner passes `--agent <name>`, so the session IS the
    #    agent (.claude/agents/<name>.md loads). Without it the session is a plain
    #    orchestrator, and the runner's Agent(<agent>) self-spawn deny blocks the
    #    very dispatch a template asks for: the run falls back to a general-purpose
    #    subagent that never sees the agent definition. That has been true of every
    #    dispatch-template agent since 2026-10-02 (subagent_stats.by_type in
    #    runtime/agents/*.json: 0 self-dispatches since, 100+ the two weeks before).
    #
    #    Money. On this box Sonnet 5 bills ~$2/Mtok input-equivalent vs Opus 5
    #    ~$5.3 (fit from runtime/agents/*.json envelopes), so midas's last full run
    #    (07-28, Opus 5 1M, $2.65) would be ~$1.00 here. MaxBudgetUsd $2.00 per run
    #    is 2x that. DailyBudgetUsd carves both out of the shared $30 pool. Neither
    #    holds the decision's kill line (> $10/week combined): a daily cap only
    #    gates the NEXT run, and _score.ps1 retries + autoresearch pass
    #    -IgnoreBudget. The rolling 7-day group cap ($JarvisWeeklyBudgetGroups,
    #    below) is what holds it.
    @{
        Agent          = "midas"
        TaskName       = "JARVIS-Agent-Midas"
        PromptTemplate = "midas-autonomous.md"
        MaxInputTokens = 400000
        MaxTurns       = 25
        Model          = "claude-sonnet-5"
        RunAsAgent     = $true
        DailyBudgetUsd = 2.00
        MaxBudgetUsd   = 2.00
        Autoresearch   = @{ Mode = "window" }
        Description    = "Alt. Ego marketing execution — Ferrari concept -> 5 platform-native posting-ready cuts. On demand + autoresearch sharpening; no schedule."
    },
    @{
        Agent          = "pagani"
        TaskName       = "JARVIS-Agent-Pagani"
        PromptTemplate = "pagani-on-midas.md"
        MaxInputTokens = 400000
        # 30, not 25: a start frame (jarvis-reels/still-cli.mjs) is one tool call
        # per shot. The $2.00 per-run ceiling binds before this on a heavy list.
        MaxTurns       = 30
        Model          = "claude-sonnet-5"
        RunAsAgent     = $true
        DailyBudgetUsd = 2.00
        MaxBudgetUsd   = 2.00
        Description    = "Alt. Ego video production — newest Midas shot list -> free start frames, animate spec, finishing EDL. Watcher-triggered + on demand; no schedule. Never publishes."
    },
    @{
        Agent          = "ford"
        TaskName       = "JARVIS-Agent-Ford"
        PromptTemplate = "ford-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "09:00"
        MaxInputTokens = 400000
        MaxTurns       = 25
        Autoresearch   = @{ Mode = "window" }   # usage cut 2026-07-14: 247->window (all-day ~8 fires -> 2 overnight). Personal research isn't time-sensitive. Revert to "247" to restore.
        Description    = "Personal research — next litreview topic from areas/personal/ford/queue.md."
    },
    # ── Kenny runs SIX reads a market day. All fire `_runner.ps1 -Agent kenny`
    #    on the same prompt template (kenny-markets.md); the agent infers WHICH
    #    session it is from the wall clock (ET), so the `At` times below double
    #    as the session boundaries — keep them ordered and non-overlapping, and
    #    keep them in sync with the "Scope by time of day" table in the prompt.
    #    Times are ET (Kenneth's TZ). Exactly ONE entry carries Autoresearch so
    #    the per-agent JARVIS-Autoresearch-Kenny task is registered once.
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "08:45"   # after the 08:30 ET data prints, before the 09:30 open
        MaxInputTokens = 300000
        MaxTurns       = 20
        Autoresearch   = @{ Mode = "247" }
        # Model override (agent-level — first kenny entry wins, like PromptTemplate).
        # Markets reads summarize live tape; Sonnet is ~5x cheaper than Opus and
        # plenty for the job (~$0.40/read vs ~$2). Remove to fall back to the CLI default.
        Model          = "claude-sonnet-4-6"
        # Dedicated daily sub-budget (agent-level). Kenny runs 6 reads/day; this
        # carves it OUT of the shared $JarvisDailyBudgetUsd pool so it neither
        # starves the other agents nor gets starved by them. _runner.ps1 enforces
        # it against kenny's own today spend. On Sonnet a read runs ~$0.89 (measured
        # 2026-06-18), so 6 reads ≈ $5.34/day; $7 leaves headroom for retries +
        # the autoresearch loop. Raise/lower here.
        # 7.00 -> 9.50 on 2026-11-09 for the Sun-Thu desk pulse (kenny-desks.md,
        # ~$1.5-2.5 a run on Sonnet), which would otherwise trip this cap on
        # weekdays and skip as "budget hit".
        DailyBudgetUsd = 9.50
        Description    = "Markets Intelligence — the PRE-MARKET read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Open"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "09:45"
        MaxInputTokens = 300000
        MaxTurns       = 20
        # No Autoresearch — the pre-market run owns the 24/7 slot for kenny.
        Description    = "Markets Intelligence — the OPEN read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Midday"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "12:30"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Markets Intelligence — the MIDDAY read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Preclose"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "15:00"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Markets Intelligence — the PRE-CLOSE read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Close"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "16:15"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Markets Intelligence — the CLOSE read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Postclose"
        RandomDelayMinutes = 2   # tape-pinned; must not drift off the market clock
        PromptTemplate = "kenny-markets.md"
        Daily          = $true
        At             = "17:30"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Markets Intelligence — the POST-CLOSE read for the /markets terminal."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Podcast"
        PromptTemplate = "kenny-podcast.md"
        Daily          = $true
        At             = "18:15"
        MaxInputTokens = 200000
        MaxTurns       = 15
        Description    = "Markets Intelligence — The Breakdown (Blockworks) podcast read for the /markets terminal."
    },
    # ── Desk pulse. Kenneth 2026-11-09: "updates on all S&T desks across all
    #    banks so i can talk about them in coffee chats". Sun-Thu evening, so
    #    every weekday morning has a fresh read. Five of the 22 bank cards
    #    refresh per run, oldest first (os/career/desk-pulse/desk_pulse.py
    #    next 5), so the whole board turns over weekly. NOTE: _runner.ps1 takes
    #    turn/token caps from the FIRST kenny entry (20 turns / 300K), not from
    #    this one; the prompt is written to finish inside 20 turns. Owner: career.
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny-Desks"
        PromptTemplate = "kenny-desks.md"
        DaysOfWeek     = @("Sunday", "Monday", "Tuesday", "Wednesday", "Thursday")
        At             = "19:00"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Markets Intelligence — S&T desk pulse (10 desks, 22 banks) for coffee chats on the /markets terminal."
    },
    # ── extro. Kenneth's directive 2026-07-28: the networking layer runs
    #    CONTINUOUSLY, not once a week. Daily daytime pass (10:00) sources new
    #    people + drafts the day's touches; the 24-7 autoresearch loop keeps
    #    sourcing and sharpening drafts around the clock between passes.
    #    Still draft-only — extro NEVER automates LinkedIn (account risk), and
    #    nothing is ever headless-scheduled to SEND. See CLAUDE.md 6 (hard rules).
    @{
        Agent          = "extro"
        TaskName       = "JARVIS-Agent-Extro"
        PromptTemplate = "extro-daily.md"
        Daily          = $true
        At             = "10:00"
        MaxInputTokens = 300000
        MaxTurns       = 35   # 20 -> 35 2026-10-28: runs died at max_turns; per-run spend now capped at the remaining daily budget (_runner.ps1)
        Autoresearch   = @{ Mode = "247" }
        Description    = "Networking 24-7 — sources new people to connect with and drafts the day's touches."
    },
    # ── hunter. The jobs/internships lane — extro's sibling. Extro owns people,
    #    hunter owns openings: sources live postings across AI / PE-VC / S&T /
    #    Sales / corp-dev / founder-edge, verifies each first-party, tracks every
    #    deadline, and builds complete ready-to-submit application packets.
    #
    #    SEPARATE AGENT IDENTITY ON PURPOSE. The obvious design was a second
    #    extro task, and it would have been silently broken: the per-agent mutex
    #    at _runner.ps1:235 SKIPS a second trigger for an agent already running
    #    rather than queuing it. extro holds 10:00 daily plus 24-7 autoresearch
    #    re-fires, so an "extro-roles" task would have lost most of its triggers
    #    and logged status=skipped instead of failing loudly. That is the same
    #    class of bug as the prior internship monitor, which was bolted onto
    #    extro's networking pass and ran exactly once (2026-07-13) before going
    #    three weeks stale with an 8-day deadline sitting unwatched.
    #
    #    08:00 so the day's deadline read lands before the 10:00 networking pass
    #    and well before the fleet's midday concurrency peak.
    #
    #    Draft-only, and stricter than draft-only: hunter never submits an
    #    application. Enforced the same way as the outbound family — there is no
    #    submit tool, so the submit verb stays Kenneth's.
    @{
        Agent          = "hunter"
        TaskName       = "JARVIS-Agent-Hunter"
        PromptTemplate = "hunter-daily.md"
        Daily          = $true
        At             = "08:00"
        MaxInputTokens = 300000
        MaxTurns       = 35   # 20 -> 35 2026-10-28: runs died at max_turns; per-run spend now capped at the remaining daily budget (_runner.ps1)
        # 2026-09-06 -- Kenneth ratified a dedicated carve-out. WHY, and why this number:
        #
        #   hunter was in the SHARED pool ($JarvisDailyBudgetUsd, $30). It fires at 08:00,
        #   by which time other agents had already spent $31-$77, so the gate skipped it on
        #   ELEVEN of twelve days from 08-25. Its one completed pass (08-31) cost $62.17 --
        #   more than twice the whole pool it was drawing from. Under the shared pool this
        #   agent could only ever run by accident.
        #
        #   READ THE GATE BEFORE CHANGING THIS NUMBER. _runner.ps1 checks spend BEFORE the
        #   run: `if ($thisAgentSpend -ge $cap)`. Today's spend is $0 at 08:00, so ANY cap
        #   above zero lets the day's FIRST pass start. The cap does not size a pass -- it
        #   decides how many passes stack, which matters because this agent carries
        #   Autoresearch Mode 247 and can re-fire.
        #
        #   $40 is therefore deliberately BELOW the $62 single-pass cost: pass one starts
        #   (0 < 40), and pass two is refused (62 >= 40). That buys exactly one pass a day
        #   and caps this agent near $62/day rather than letting the 24/7 lane stack them.
        #   Raising this ABOVE ~$62 does not buy a better pass -- it buys a second one.
        #
        #   Standing cost: ~$62/day, which roughly triples the box's daily agent spend on
        #   top of the $30 shared pool. That is the trade Kenneth accepted; revisit it
        #   against docs/jarvis-usage-control.md if the board is still at zero submissions.
        DailyBudgetUsd = 40.00
        Autoresearch   = @{ Mode = "247" }
        Description    = "Opportunity board 24-7 — sources roles across 6 lanes, tracks deadlines, builds ready-to-submit application packets."
    },
    # ── pirate. Seton Hall alumni relations for the Hall Street Fund (the SMIF
    #    Kenneth analyses/PMs for). Sources alumni in markets seats, drafts the
    #    speaker-event and networking-event asks. Draft-only, same as extro.
    @{
        Agent          = "pirate"
        TaskName       = "JARVIS-Agent-Pirate"
        PromptTemplate = "pirate-alumni.md"
        Daily          = $true
        At             = "11:00"
        MaxInputTokens = 300000
        MaxTurns       = 35   # 20 -> 35 2026-10-28: runs died at max_turns; per-run spend now capped at the remaining daily budget (_runner.ps1)
        Autoresearch   = @{ Mode = "247" }
        Description    = "Seton Hall alumni relations — speaker + networking events for the Hall Street Fund."
    },
    @{
        Agent          = "vision"
        TaskName       = "JARVIS-Agent-Vision"
        PromptTemplate = "vision-daily.md"
        Daily          = $true
        At             = "05:30"
        MaxInputTokens = 400000
        MaxTurns       = 40   # 25 -> 40 2026-10-28: runs died at max_turns; per-run spend now capped at the remaining daily budget (_runner.ps1)
        Autoresearch   = @{ Mode = "window" }   # usage cut 2026-07-14: 247->window (all-day ~8 fires -> 2 overnight). Security learning isn't time-sensitive. Revert to "247" to restore.
        Description    = "Security + coding learning — next topic from areas/learning/vision/queue.md. Proactive counterpart to Ultron."
    },
    # ── Chief-of-staff layer. These sit ABOVE the worker agents: each reviews +
    #    synthesizes + steers its domain fleet once a week (Sunday evening, after
    #    the week's worker runs). No Autoresearch field — a chief produces a rollup,
    #    not a scored research brief, so the autoresearch loop must not touch it.
    @{
        Agent          = "rolls"
        TaskName       = "JARVIS-Agent-Rolls"
        PromptTemplate = "rolls-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "18:00"
        MaxInputTokens = 500000
        MaxTurns       = 25
        Description    = "Auctus chief of staff — QA + synthesize + steer the Auctus fleet (mercedes/bmw/aston/lambo); one weekly rollup."
    },
    @{
        Agent          = "maybach"
        TaskName       = "JARVIS-Agent-Maybach"
        PromptTemplate = "maybach-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "18:30"
        MaxInputTokens = 500000
        MaxTurns       = 25
        Description    = "Alt. Ego chief of staff — QA + synthesize + steer the Alt. Ego fleet (bugatti/ferrari/midas/pagani); one weekly rollup."
    },
    # ── Executive layer. The Chairman sits ABOVE the chiefs (rolls/maybach) and
    #    runs DAILY — it's the "decide what to work on" brain. Reads compass +
    #    both businesses' north-star ramps + KPIs + the chiefs' rollups + the bus,
    #    finds the gap to each ramp, and steers the fleet to close it (reorder
    #    queues + dispatch gap-fillers between cron runs). No Autoresearch — it
    #    produces an executive brief, not a scored research brief. Runs FIRST
    #    (05:00) so its steer lands before the day's workers read their queues.
    #    Dedicated $2/day sub-budget (carved out of the shared pool) so a cheap
    #    daily planning pass neither starves the workers nor gets starved. Sonnet
    #    — synthesis/steering, not deep research; ~5x cheaper than Opus.
    @{
        Agent          = "chairman"
        TaskName       = "JARVIS-Agent-Chairman"
        PromptTemplate = "chairman-daily.md"
        Daily          = $true
        At             = "05:00"
        MaxInputTokens = 300000
        # 20 -> 32 on 2026-08-17, from the run log rather than from a guess.
        # 6 of the last 14 runs (43%) died at the cap, every one of them at turn
        # 21. Successful runs land at 14-28 turns (avg 23.6) and cost $0.59-$1.60
        # (avg $1.22) -- so 20 was cutting the distribution roughly in half.
        #
        # The cap was NOT saving money. Capped runs cost $1.29-$2.32; the single
        # most expensive run in the sample (08-16, $2.32) was a CAPPED one. Paying
        # for 21 turns and getting a truncated pass is worse than paying for 28 and
        # getting a finished one. 32 = observed max 28 + headroom, and the expected
        # cost still sits under the $2.00 sub-budget below.
        #
        # NOTE: _runner.ps1 resolves an agent's entry with Select-Object -First 1,
        # so THIS entry's MaxTurns governs every chairman dispatch -- including the
        # later 18:xx synthesis entry, whose own MaxTurns = 15 has therefore never
        # applied. Raising a ceiling cannot lengthen a run that finishes early, so
        # the cheap synthesis pass is unaffected.
        MaxTurns       = 32
        Model          = "claude-sonnet-4-6"
        DailyBudgetUsd = 2.00
        Description    = "Executive — daily gap-to-ramp read across Auctus + Alt. Ego; steers the fleet, escalates anomalies. Internal only."
    },
    # ── Competitive-intel lane. Spotter watches the agencies selling what Auctus
    #    sells (anchor: Sean Purvis / Sureflow + a rotating peer) and feeds the
    #    Chairman's daily read. Weekly is enough — competitor offers/pricing move
    #    in weeks, not hours. Runs Monday 06:30 (before mercedes 07:00) so its
    #    threat/tactic deltas are fresh when the Auctus research week starts.
    #    Sonnet — diff + synthesis, not deep research. Internal only (reads public
    #    surfaces, never contacts a competitor). No Autoresearch.
    @{
        Agent          = "spotter"
        TaskName       = "JARVIS-Agent-Spotter"
        PromptTemplate = "spotter-weekly.md"
        DaysOfWeek     = @("Monday")
        At             = "06:30"
        MaxInputTokens = 400000
        MaxTurns       = 25
        Model          = "claude-sonnet-4-6"
        Description    = "Auctus competitive-intel — watches Sureflow + peers, diffs offers/pricing/tactics, feeds the Chairman."
    },
    # ── Investment & venture scouting lane. Berkshire hunts asymmetric, durable,
    #    under-owned opportunities across four lanes (uncreated markets to build /
    #    high-margin businesses to acquire / under-the-radar equities / the
    #    hold-forever portfolio) and tracks them FOREVER in a watchlist +
    #    append-only portfolio ledger. Weekly is right — investment theses compound
    #    over quarters, not hours; the value is durable tracking, not a live feed.
    #    Runs Saturday 08:00 (after bugatti 07:00), giving Kenneth a scout brief to
    #    mull over the weekend. Its top find surfaces as one line in the Chairman's
    #    06:00 daily digest. No Model override — this drives money decisions, so it
    #    inherits the strong default model. Draws the shared $30 pool. NO
    #    Autoresearch (a deep weekly origination pass, not a sharpened-brief loop).
    @{
        Agent          = "berkshire"
        TaskName       = "JARVIS-Agent-Berkshire"
        PromptTemplate = "berkshire-weekly.md"
        DaysOfWeek     = @("Saturday")
        At             = "08:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
        Description    = "Investment & venture scout — hunts uncreated markets / high-margin businesses / under-radar equities / hold-forever portfolio; tracks forever. Origination + tracking only, never executes."
    },
    # ── Inbox hygiene lane. The inbox-processor drains inbox.md daily: deletes
    #    auto-generated log noise (agent run notifications, SHELL-DENIED lines),
    #    classifies human items, routes the confident ones to areas/projects/
    #    research, and leaves only [?]/[DECIDE] for Kenneth. Fixes the "inbox is a
    #    318-item graveyard" failure — /morning was the only thing that routed it,
    #    and /morning is manual. Runs 06:15 (after the chairman digest, before the
    #    07:00 workers). Sonnet — classification, not research. Draws shared pool.
    #    NO Autoresearch (a routing pass, not a scored brief).
    @{
        Agent          = "inbox-processor"
        TaskName       = "JARVIS-Agent-Inbox"
        PromptTemplate = "inbox-processor.md"
        Daily          = $true
        At             = "06:15"
        MaxInputTokens = 300000
        MaxTurns       = 25
        Model          = "claude-sonnet-4-6"
        Description    = "Inbox hygiene — drains log noise, classifies + routes inbox.md items, leaves only [?]/[DECIDE]. Internal only; append-only; no re-dispatch."
    },
    # ── NEW (build-not-activated 2026-06-23): added by automation build ──
    #    These two entries are written but NOT yet registered — install-cron.ps1
    #    has not been re-run. They become live Scheduled Tasks only on the next
    #    install-cron.ps1 pass.
    #
    #    dyno — Auctus outbound orchestrator on a Tue/Thu cadence. Today dyno
    #    fires ONLY when bmw completes (bmw->dyno bus chain), so leads sitting in
    #    kanban stages 0-1 from prior weeks never get re-routed between bmw runs.
    #    This cadence pass re-reads the deals kanban directly and re-routes the
    #    stragglers. NO Autoresearch (orchestrator/router, not a scored research
    #    brief — same as the chiefs). Draws the shared $30 pool. The bmw->dyno
    #    chain still fires it on the weekly fresh batch — the two paths are
    #    complementary (weekly batch vs cadence re-route of un-actioned leads).
    @{
        Agent          = "dyno"
        TaskName       = "JARVIS-Agent-Dyno"
        PromptTemplate = "dyno-cadence.md"
        DaysOfWeek     = @("Tuesday", "Thursday")
        At             = "06:30"
        MaxInputTokens = 400000
        # 20 was sized against the 2026-07-29 queue, which dyno cleared in 16
        # turns. The sourced backlog has since grown to 654 leads and the 07-31
        # re-run died at turn 21 on max_turns, having spent $2.84 to produce
        # nothing — an exhausted turn budget yields no brief at all, so the whole
        # run is wasted. dyno is the routing bottleneck (654 sourced vs 159
        # contacted); the extra headroom costs ~$3 and is the cheapest agent in
        # the fleet to give it to.
        MaxTurns       = 40
        Description    = "Auctus outbound orchestrator — re-reads the deals kanban directly, re-verifies + re-routes un-actioned leads to channels. Draft-only; NEVER sends."
    },
    # ── chairman (SECOND TaskName) — daily morning aggregator at 06:00. Distinct
    #    TaskName from JARVIS-Agent-Chairman (the 05:00 steer), which is allowed
    #    (kenny carries six). Rolls overnight agent briefs into ONE ranked digest
    #    so Kenneth wakes to a single note (keeps the main thread clean per
    #    CLAUDE.md rules 3/4). EVERY tuning field here is ADVISORY, not just
    #    Model/DailyBudgetUsd: _runner.ps1 resolves the whole entry with
    #    Select-Object -First 1, so the 05:00 entry governs Model, budget AND
    #    MaxTurns. The `MaxTurns = 15` below has therefore never taken effect —
    #    this pass has always run at the 05:00 entry's cap (20 until 2026-08-17,
    #    32 after). Corrected here 08-17 because the old wording claimed the 15
    #    was what kept the digest cheap, which would misdirect the next person
    #    costing this lane. What actually keeps it inside $2 is the prompt: a
    #    single-call synthesis finishes well short of any of these ceilings, and
    #    raising a ceiling cannot lengthen a run that ends early. The $2
    #    sub-budget is SHARED across both chairman fires/day.
    #    NO Autoresearch (a digest, not a scored brief).
    @{
        Agent          = "chairman"
        TaskName       = "JARVIS-Agent-Chairman-Digest"
        PromptTemplate = "chairman-morning-digest.md"
        Daily          = $true
        At             = "06:00"
        MaxInputTokens = 300000
        MaxTurns       = 15
        Model          = "claude-sonnet-4-6"
        DailyBudgetUsd = 2.00
        Description    = "Executive — morning aggregator: rolls up overnight agent briefs into one ranked digest. Internal only, no re-dispatch."
    },
    # ── Knowledge-review lane. `learned` runs the /learned weekly knowledge review
    #    autonomously so it happens CONSISTENTLY (the manual command was the only
    #    trigger, and it persisted nothing — the review evaporated each week). This
    #    run appends a permanent block to journal/learned/ledger.md — the forever
    #    record of whether Kenneth's second brain is compounding toward the thesis
    #    (philosophy/psychology/finance), not just accumulating. Runs Sunday 19:00,
    #    after the week's ingests + the chiefs' rollups (rolls 18:00 / maybach 18:30)
    #    so it captures the full week. It writes to journal/, not the wiki agents dir,
    #    so the runner logs "(no wiki brief)" — expected, not a failure. Sonnet — a
    #    read-and-synthesize review, not research. Draws the shared pool. NO
    #    Autoresearch (nothing to score; the ledger append IS the deliverable).
    # ── Pipeline hygiene lane. lambo had NO trigger of any kind — the board was
    #    only ever regenerated by a manual /pipeline read, and on 2026-08-02
    #    board.md still literally read "To be generated from deals.json" while
    #    deals.json carried the live pipeline. The KPI surface was dark.
    #
    #    Step 0 of the prompt runs `python bin/lambo-board.py` (deterministic, no
    #    LLM) BEFORE any model work. That split is load-bearing: lambo has never
    #    completed a logged run, because every prior dispatch asked the model to
    #    transcribe an 800KB JSON into markdown behind a 420s wall and the regen
    #    ate the whole budget before the analytical legs ran. The script does it
    #    in 40ms; the model gets the full timeout for the sweep it's actually for.
    #
    #    07:30 — after hunter (08:00 is the deadline read) would be too late for a
    #    morning call sheet, and 07:30 is a free slot between the 07:00 research
    #    pair and the 08:00 block. Sonnet: reading a kanban and ranking overdue
    #    follow-ups is classification, not research. $1.50/day sub-budget carved
    #    OUT of the shared pool so a daily hygiene pass can never starve bmw/dyno
    #    the way the 2026-07-31 overrun did. NOT in JarvisAgentRequiresBrief and
    #    NOT on Autoresearch — lambo writes state to areas/, never a wiki brief,
    #    so there is nothing for the brief gate or the scoring loop to grade.
    @{
        Agent          = "lambo"
        TaskName       = "JARVIS-Agent-Lambo"
        PromptTemplate = "lambo-daily.md"
        Daily          = $true
        At             = "07:30"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Model          = "claude-sonnet-4-6"
        DailyBudgetUsd = 1.50
        Description    = "Auctus pipeline hygiene — regenerates the board deterministically, then sweeps overdue/stale/signal-changed deals into a daily call sheet. Internal only; never sends."
    },
    # ── Habit-architecture lane. structuro had no trigger either — the /habit
    #    command was the only entry point, so the architecture was designed once
    #    and then never scored against the weeks that followed. A habit system
    #    nobody reviews is indistinguishable from one that isn't running.
    #
    #    Sunday 10:00 — the daily notes for the week are complete by then, and it
    #    lands well clear of the Sunday evening stack (ford 09:00 is the only
    #    neighbour; rolls 18:00 / maybach 18:30 / learned 19:00 are hours away).
    #    Review mode, not build: it scores the existing stacks against the week's
    #    evidence and patches exactly ONE broken link. Sonnet — reading daily
    #    notes and diagnosing which of the Four Laws broke is synthesis, not
    #    research. Weekly cadence means the $1.50/day cap is effectively $1.50/wk.
    #    NO Autoresearch (a review pass, not a brief to iteratively sharpen), but
    #    structuro IS already in JarvisAgentRequiresBrief below — so a run that
    #    files no brief correctly logs status=error reason=no_brief.
    @{
        Agent          = "structuro"
        TaskName       = "JARVIS-Agent-Structuro"
        PromptTemplate = "structuro-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "10:00"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Model          = "claude-sonnet-4-6"
        DailyBudgetUsd = 1.50
        Description    = "Habit architecture — weekly review: scores each habit stack against the week's daily notes, names the broken law, patches one link. Internal only."
    },
    # ── hermes-mail — WRITTEN BUT DELIBERATELY NOT REGISTERED (2026-08-02).
    #
    #    Uncommenting this block is NOT sufficient to make it work, and registering
    #    it as-is would produce a task that burns budget to accomplish nothing.
    #    Two independent blockers, both real as of this date:
    #
    #      1. NO GMAIL MCP SERVER IS WIRED. `.mcp.json` carries playwright, stripe,
    #         calendly, supabase, and linkedin — there is no gmail entry, and
    #         nothing in .claude/settings*.json references one. hermes-mail's tool
    #         list is allow-listed to mcp__claude_ai_Gmail__* verbs, which come
    #         from the INTERACTIVE claude.ai connector. A headless `claude -p`
    #         spawned by _runner.ps1 would start with none of those tools bound.
    #
    #      2. THE CONNECTOR POINTS AT THE WRONG MAILBOX. The claude.ai Gmail
    #         connector is bound to astanwa@, which is empty. Kenneth's actual mail
    #         is kenneth.lionel73@. So even if (1) were solved, a daily triage pass
    #         would faithfully report an empty inbox every morning, forever — the
    #         most expensive possible no-op, and a false all-clear on real mail.
    #
    #    Unblock order: land @shinzolabs/gmail-mcp (PINNED — never float @latest in
    #    a scheduled dispatch, per CLAUDE.md 6) in .mcp.json against the correct
    #    mailbox, have ultron audit it as a supply-chain review the same as any new
    #    MCP, verify hermes-mail can read a real thread headless, and only THEN
    #    uncomment. Draft-only stays non-negotiable: no send verb, ever.
    #
    # @{
    #     Agent          = "hermes-mail"
    #     TaskName       = "JARVIS-Agent-Hermes"
    #     PromptTemplate = "hermes-triage.md"   # NOT YET WRITTEN
    #     Daily          = $true
    #     At             = "06:45"
    #     MaxInputTokens = 200000
    #     MaxTurns       = 15
    #     Model          = "claude-sonnet-4-6"
    #     DailyBudgetUsd = 1.50
    #     Description    = "Email triage — tags + prioritizes inbound, logs one-line summaries. Reads only; NEVER sends."
    # },
    @{
        Agent          = "learned"
        TaskName       = "JARVIS-Learned-Weekly"
        PromptTemplate = "learned-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "19:00"
        MaxInputTokens = 300000
        MaxTurns       = 15
        Model          = "claude-sonnet-4-6"
        Description    = "Knowledge review — weekly /learned pass; appends the permanent knowledge-review entry to journal/learned/ledger.md. Internal only; append-only; no pages/ writes."
    }
)

# Shared daily pool for agents WITHOUT their own DailyBudgetUsd. Raised 10 -> 30
# (2026-06-20) when the Chairman autonomy layer went in — the fleet now runs a
# daily executive pass + more frequent gap-fill dispatches. Kenny ($7) and the
# Chairman ($2) are carved OUT of this pool (own sub-budgets); this $30 is what
# every other agent draws down collectively per day. Hard stop in _runner.ps1.
$global:JarvisDailyBudgetUsd = 30.00
$global:JarvisRepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path

# ─── Rolling 7-day budget groups ─────────────────────────────────────────
#
# A daily cap cannot hold a WEEKLY line. DailyBudgetUsd is a pre-flight check, so
# it only ever gates the next run, and every automated re-run path passes
# -IgnoreBudget (_score.ps1 below-floor retries, _autoresearch.ps1 iterations).
# A group cap here is checked by _runner.ps1 on EVERY run, -IgnoreBudget or not;
# only an explicit, manual -IgnoreWeeklyCap passes it. _autoresearch.ps1 checks it
# too, so an exhausted group doesn't pay to score briefs it can't act on.
#
# Spend = every agent-usage.log line in the trailing 7x24h whose agent= OR base=
# names a group member: runner runs (agent=midas), scoring lanes (agent=midas-score
# base=midas) and bus dispatches (agent=midas-dispatch base=midas) alike.
#
# altego-content-seats: the decision's kill line is > $10/week for midas + pagani
# combined. The cap is pre-flight too, so worst case = cap + whatever is already
# in flight when it trips: 5.50 + 2 x 2.00 (MaxBudgetUsd) = $9.50.
$global:JarvisWeeklyBudgetGroups = @{
    'altego-content-seats' = @{
        Agents = @('midas', 'pagani')
        CapUsd = 5.50
        Source = 'decisions/2026-10-09-midas-pagani-claude-lane.md'
    }
}

# $null when the agent is in no group, else that group's trailing-7-day state.
# Get-Content (FileShare.ReadWrite) like the daily check in _runner.ps1, because a
# writer may hold the ledger open. Timestamps compare ORDINALLY: a culture-aware
# string compare gives '-' special weight.
function Get-JarvisWeeklyBudgetState {
    param(
        [Parameter(Mandatory)][string]$ForAgent,
        [Parameter(Mandatory)][string]$LedgerPath
    )
    foreach ($groupName in $global:JarvisWeeklyBudgetGroups.Keys) {
        $grp = $global:JarvisWeeklyBudgetGroups[$groupName]
        if ($grp.Agents -notcontains $ForAgent) { continue }
        $sinceStamp = (Get-Date).AddDays(-7).ToString('yyyy-MM-ddTHH:mm:ss', [System.Globalization.CultureInfo]::InvariantCulture)
        $weekSpend = 0.0
        if (Test-Path $LedgerPath) {
            foreach ($ledgerLine in (Get-Content $LedgerPath)) {
                if ($ledgerLine.Length -lt 19) { continue }
                if ([string]::CompareOrdinal($ledgerLine.Substring(0, 19), $sinceStamp) -lt 0) { continue }
                $tokAgent = if ($ledgerLine -match 'agent=(\S+)') { $Matches[1] } else { '' }
                $tokBase  = if ($ledgerLine -match '\sbase=(\S+)') { $Matches[1] } else { '' }
                if (($grp.Agents -notcontains $tokAgent) -and ($grp.Agents -notcontains $tokBase)) { continue }
                if ($ledgerLine -match 'cost_usd=([0-9.]+)') { $weekSpend += [double]$Matches[1] }
            }
        }
        return [pscustomobject]@{
            Group    = $groupName
            CapUsd   = [double]$grp.CapUsd
            SpentUsd = $weekSpend
        }
    }
    return $null
}

# ─── Result-cache freshness windows (minutes) ─────────────────────────────
#
# Nothing in the fleet ever asked "have we already done this?", so every trigger
# paid full price for work it already owned. 2026-07-31 alone: extro ran three
# passes (~$21 for one usable brief), kenny rewrote markets-open.md four times
# in 22 minutes (~$8.40), bugatti burned two 900s timeouts on a byte-identical
# proov verification. That duplicate spend is what pushed the shared pool to
# $37.83 against the $30 cap above and locked bmw and dyno out for the day.
#
# _runner.ps1 keys the cache on the FULLY COMPOSED prompt, so within an agent's
# window an identical task serves the existing brief for $0 and logs
# `status=cached`. A retry-hint run has a novel prompt and always misses, which
# is what a retry is for.
#
# OPT-IN, and deliberately so: an agent absent from this table always runs. A new
# agent can never start serving stale work because nobody thought about it. An
# individual registry entry may override with its own CacheTtlMinutes.
#
# ABSENT ON PURPOSE — do not add without deciding the staleness is acceptable:
#   spotter — competitive intel; a stale competitor read is a false all-clear.
$global:JarvisAgentCacheTtlMin = @{
    # kenny — 25m, and the number is load-bearing. All SIX market triggers share
    # ONE template (kenny-markets.md), so every market run composes an identical
    # prompt and hashes identically; nothing about the trigger name reaches the
    # key. The only thing separating a legitimate 09:45 open read from a 08:45
    # replay is TIME. Tightest legitimate gap in the schedule is 60 minutes
    # (08:45 -> 09:45); every other gap is 75-165. 25m therefore cannot span two
    # scheduled runs, while collapsing wake-replay storms — 2026-07-31 fired four
    # kenny runs inside 21 minutes, all writing markets-open.md, for ~$8.40.
    # Residual risk, accepted knowingly: a replay that lands LATE, close to a real
    # trigger, can serve a read up to 25 minutes old. On an opening tape that is a
    # real gap. Shrink this before widening it, and never past 60.
    'kenny'    = 25
    # Outreach + lead-gen: same-day replays are pure waste, next-day is real work.
    'extro'    = 240
    'pirate'   = 240
    'aston'    = 240
    'bmw'      = 240
    # Research: findings hold for the better part of a day.
    'mercedes' = 720
    'bugatti'  = 720
    'ferrari'  = 720
    'ford'     = 720
    'vision'   = 720
    # Orchestration/routing: re-reads live state, so keep the window tight.
    'chairman' = 120
    'dyno'     = 60
    'inbox-processor' = 60
    # lambo — 60m. Re-reads live pipeline state, so keep it tight; the scheduled
    # gap is 24h, so this can never span two real runs. Its job here is purely to
    # collapse the wake-replay storm (the 2026-07-30 catch-up dump fired 25 tasks
    # in three seconds), not to serve yesterday's call sheet.
    'lambo'    = 60
    # structuro — 720m. Weekly cadence, so 12h cannot span two scheduled runs,
    # while still absorbing a same-day replay. Do NOT raise this past ~24h: the
    # prompt is byte-identical week to week, so a longer window would serve last
    # week's review as this week's and the scorecard would silently freeze.
    'structuro' = 720
}

# ─── Agents that MUST file a wiki brief ───────────────────────────────────
#
# The runner logs status=ok whenever the CLI returns without an API error, even
# if the agent filed nothing. That is the same false-green class the hard-failure
# gate in _runner.ps1 was written to kill: a dead run recorded as a cheap one.
#
# 2026-07-31, bmw: ran 25 minutes, spent $37.38 (125% of the entire daily fleet
# cap), ended its turn with "BMW resumed in the background to write the
# deliverables. Waiting on it." — no such process existed, the brief was never
# written, and the ledger still called it `status=ok`. Nothing anywhere flagged
# that the most expensive run of the day produced no filed output.
#
# Membership here means "a run that files no brief is a FAILED run": it logs
# status=error reason=no_brief with the real cost, and is never cached. Opt-in,
# because plenty of agents legitimately file nothing — inbox-processor writes to
# inbox.md and its run log, and the chiefs/orchestrators write state, not briefs.
# Every agent listed below has a brief in JARVIS/wiki/raw/agents/<agent>/ on
# record, so this describes what they already do, not a new demand on them.
$global:JarvisAgentRequiresBrief = @(
    'mercedes', 'bmw', 'aston', 'bugatti', 'ferrari', 'midas', 'pagani',
    'ford', 'vision', 'extro', 'pirate', 'spotter', 'berkshire', 'bolt',
    'structuro', 'kenny', 'chairman', 'rolls', 'maybach'
)

# ─── Per-template deliverables (lane-aware brief gate) ────────────────
#
# $JarvisAgentRequiresBrief is per-AGENT, but a multi-task agent can have one
# lane that legitimately files somewhere other than the wiki. kenny is the
# case: six market reads write JARVIS/wiki/raw/agents/kenny, while the 18:15
# podcast lane writes areas/personal/kenny/podcast-brief.md by design.
#
# The gate saw no wiki brief and logged status=error reason=no_brief on every
# podcast run — 2026-09-06 18:35, 2026-09-08 07:53, 2026-09-08 18:19 — each on
# a run whose JSON said is_error:false / subtype:success and which HAD written
# its file (18:19:05, seconds before the gate declared it a failure).
#
# The fix is a per-TEMPLATE deliverable, NOT an exemption. Dropping kenny from
# $JarvisAgentRequiresBrief would clear the badge by reintroducing exactly the
# false-green class the gate exists to catch — a market read that silently
# files nothing. A lane declares WHERE its output lands instead, and the gate
# checks THAT path under the same freshness rule as the wiki scan: written
# during this run, or it did not happen.
#
# Key   = PromptTemplate file name. install-cron.ps1 passes -PromptTemplate
#         explicitly per TaskName, so this discriminates the lanes that
#         First-1 entry resolution cannot see.
# Value = repo-relative path the lane must have written during the run.
$global:JarvisTemplateDeliverable = @{
    'kenny-podcast.md' = 'areas\personal\kenny\podcast-brief.md'
    # Lane probes (2026-10-09). A probe proves runner -> claude --agent -> ledger
    # end to end WITHOUT filing a wiki brief: a probe brief in
    # JARVIS/wiki/raw/agents/midas/ would wake the pagani watcher and the 00:15
    # autoresearch fire, and both of those spend. Run as:
    #   _runner.ps1 -Agent midas -PromptTemplate midas-lane-probe.md -MaxBudgetUsd 0.50 -SkipScoring
    'midas-lane-probe.md'  = 'os\forge\probes\midas-lane-probe.md'
    'pagani-lane-probe.md' = 'os\forge\probes\pagani-lane-probe.md'
    # Reel Studio concept lanes (2026-10-13, os/forge/reel-studio). The deliverable is
    # the work-order spec, never a wiki brief: a midas brief in JARVIS/wiki/raw/agents/
    # would wake the pagani watcher and autoresearch, and both spend. Run only by
    # os/forge/reel-studio/studio.py, which passes -NoCache -SkipScoring -MaxBudgetUsd.
    'reel-studio-aston.md' = 'os\forge\reel-studio\work\auctus\spec.json'
    'reel-studio-midas.md' = 'os\forge\reel-studio\work\altego\spec.json'
}

# --- Per-template RunAsAgent (2026-10-13) ---------------------------------
# _runner.ps1 passes `--agent <name>` when the entry has RunAsAgent OR the prompt
# template is listed here. Per template, because an agent's other lanes (aston's
# Tue/Fri weekly) must keep running exactly as before.
$global:JarvisTemplateRunAsAgent = @(
    'reel-studio-aston.md',
    'reel-studio-midas.md'
)


# ─── Autoresearch improvement loop config ────────────────────────────────
#
# These bound the autonomous improvement loop. Separate budget from the
# daytime per-agent runs so a runaway loop doesn't wreck daytime spend.

$global:JarvisAutoresearchConfig = @{
    # Legacy single combined task. Kept here only so install/uninstall can
    # unregister it — autoresearch is now per-agent (see registry Autoresearch
    # field + install-cron.ps1). The literal below is the real registered task
    # name on older machines; do not rename it or cleanup will miss it.
    LegacyTaskName      = "JARVIS-Autoresearch-Overnight"

    # Per-agent scheduling. Each tagged agent gets its own task that re-fires
    # _autoresearch.ps1 -Agent <name> on this interval.
    #   window mode → fires from WindowStart for WindowDurationHours.
    #   247 mode    → fires all day (24h) on the same interval.
    WindowStart         = "00:00"
    WindowDurationHours = 6
    RefireEveryMinutes  = 180   # usage cut 2026-07-14: 120->180 (3 fires/night -> 2). Overnight freshness ~unchanged; -33% autoresearch fires. Revert to 120 to restore.

    # Global ceiling per FIRE. Hard stop the loop when hit.
    PerFireBudgetUsd    = 10.00

    # Per-agent ceiling per FIRE (one _autoresearch run).
    PerAgentBudgetUsd   = 2.00

    # Per-agent ceiling per DAY across all fires. Sums today's agent-usage.log
    # (daytime + every autoresearch fire). This is what bounds the windowed /
    # 24-7 re-fire model — without it, per-fire caps reset each fire and daily
    # spend is unbounded. Checked before each agent and inside the iter loop.
    PerAgentDailyBudgetUsd = 3.00

    PerAgentMaxIter     = 5
    PerAgentWallMinutes = 30

    # Score ceiling. Stop improving once a brief hits this.
    ScoreCeiling        = 18

    # Don't touch briefs older than this — assume Kenneth has already moved on.
    # 247 agents get a longer window so a weekly brief (ford) stays eligible
    # between runs instead of going stale 48h after Sunday.
    MaxBriefAgeHours    = 48
    MaxBriefAgeHours247 = 240

    # Stop trying after N consecutive non-improvements per agent.
    MaxConsecutiveFlat  = 3
}
