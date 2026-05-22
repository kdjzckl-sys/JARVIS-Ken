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
# Pagani is intentionally absent — it's event-triggered by Midas's brief
# landing, not cron. See bin/agents/install-watcher.ps1 (TODO) for that.

$global:JarvisAgentRegistry = @(
    @{
        Agent          = "mercedes"
        TaskName       = "JARVIS-Agent-Mercedes"
        PromptTemplate = "mercedes-weekly.md"
        DaysOfWeek     = @("Monday")
        At             = "07:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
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
        Description    = "Auctus marketing — drafts ops-buyer LinkedIn/social copy from latest Mercedes brief."
    },
    @{
        Agent          = "bmw"
        TaskName       = "JARVIS-Agent-Bmw"
        PromptTemplate = "bmw-weekly.md"
        DaysOfWeek     = @("Tuesday")
        At             = "06:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
        Description    = "Auctus lead-gen — target list + decision-makers for latest Mercedes industry."
    },
    @{
        Agent          = "bugatti"
        TaskName       = "JARVIS-Agent-Bugatti"
        PromptTemplate = "bugatti-weekly.md"
        DaysOfWeek     = @("Wednesday", "Saturday")
        At             = "07:00"
        MaxInputTokens = 500000
        MaxTurns       = 30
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
        Description    = "Alt. Ego marketing — live-ingest next competitor in queue, decode + draft concepts."
    },
    @{
        Agent          = "ford"
        TaskName       = "JARVIS-Agent-Ford"
        PromptTemplate = "ford-weekly.md"
        DaysOfWeek     = @("Sunday")
        At             = "09:00"
        MaxInputTokens = 400000
        MaxTurns       = 25
        Description    = "Personal research — next litreview topic from areas/personal/ford/queue.md."
    },
    @{
        Agent          = "kenny"
        TaskName       = "JARVIS-Agent-Kenny"
        PromptTemplate = "kenny-daily.md"
        Daily          = $true
        At             = "06:00"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Daily pre-market macro + watchlist pulse for Kenneth."
    },
    @{
        Agent          = "extro"
        TaskName       = "JARVIS-Agent-Extro"
        PromptTemplate = "extro-weekly.md"
        DaysOfWeek     = @("Monday")
        At             = "10:00"
        MaxInputTokens = 300000
        MaxTurns       = 20
        Description    = "Networking — who's gone quiet, who to reach out to this week."
    }
)

$global:JarvisDailyBudgetUsd = 5.00
$global:JarvisRepoRoot = (Resolve-Path "$PSScriptRoot\..\..").Path

# ─── Autoresearch overnight loop config ──────────────────────────────────
#
# These bound the autonomous improvement loop that runs nightly. Separate
# budget from the daytime per-agent runs so a runaway overnight doesn't
# wreck tomorrow's daytime spend.

$global:JarvisAutoresearchConfig = @{
    # When the overnight task fires.
    TaskName            = "JARVIS-Autoresearch-Overnight"
    At                  = "02:00"
    Daily               = $true

    # Global ceiling on overnight spend. Hard stop the loop when hit.
    NightlyBudgetUsd    = 10.00

    # Per-agent ceilings.
    PerAgentBudgetUsd   = 2.00
    PerAgentMaxIter     = 5
    PerAgentWallMinutes = 30

    # Score ceiling. Stop improving once a brief hits this.
    ScoreCeiling        = 18

    # Don't touch briefs older than this — assume Kenneth has already moved on.
    MaxBriefAgeHours    = 48

    # Stop trying after N consecutive non-improvements per agent.
    MaxConsecutiveFlat  = 3
}
